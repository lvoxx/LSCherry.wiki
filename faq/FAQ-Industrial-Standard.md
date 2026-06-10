# FAQ — Industrial Standard

---

## Team Workflows

### How does LSCherry handle synchronization across a team?

LSCherry is designed with team production in mind. The Cherry object acts as a single source of truth for all node groups. Because it can be linked as a Blender Asset Library, every team member references the same version of every node group. Updating the Cherry object in the shared library propagates changes across all linked files automatically on next open.

### How should we version-manage LSCherry in a production?

Best practice:

1. Place the Cherry object in a dedicated collection named `LSCherry-<version>` (e.g. `LSCherry-1.0.2`).
2. Exclude that collection from the view layer so it does not render.
3. Store it in a shared Asset Library file that all team members link to.

This makes the active LSCherry version immediately visible to everyone and prevents accidental version drift between artists.

### What is the recommended upgrade strategy for an ongoing production?

- **Minor upgrades**: Add the new Cherry version alongside the old one. Migrate materials asset-by-asset. Remove the old collection only when migration is complete. Deprecated nodes are not removed in minor releases, so existing materials continue to work during the transition.
- **Major upgrades** (e.g. 1.x → 2.x): Plan a dedicated migration sprint. Major versions may remove deprecated nodes and change structural conventions. Follow the [Migrate Guide](../Migrate-Guide) closely and test a representative sample of assets before rolling out.

### We merge multiple `.blend` files into a single file. How does LSCherry handle this?

LSCherry nodes are referenced by name. As long as all source files use the same Cherry version (same node group names), merging is seamless — Blender deduplicates node groups with identical names. If different versions are mixed, some nodes may be duplicated with version-suffixed names. Standardize all assets on one version before merging.

---

## Blender Version Management

### Our project will span multiple Blender versions. What should we plan for?

LSCherry is tested across a carefully selected range of Blender versions and follows strict backward compatibility within a major version. Use the version range stated in the [LSCherry Framework](../LSCherry-Framework) overview to guide your Blender version policy. Avoid upgrading Blender mid-production without first checking the [Migrate Guide](../Migrate-Guide) for any required adjustments.

### When Blender releases a new version, how quickly does LSCherry support it?

Support is added after internal QA confirms the new Blender version is stable for production use. Monitor the [LSCherry GitHub releases](https://github.com/lvoxx/LSCherry/releases) for announcements.

---

## Node Quality & Code Standards

### What quality standards do LSCherry nodes follow?

- **No circular dependencies** between node groups — a clean, layered node hierarchy.
- **Named, typed sockets** with documented defaults and ranges on every input and output.
- **Stable naming** — nodes and sockets are not renamed without a migration path, preventing "missing resource" errors in production files.
- **Single-threaded processing flow** — the main shading chain is predictable and easy to debug.

### Can we extend LSCherry with custom nodes?

Yes. LSCherry is modular by design. You can add custom node groups alongside the Cherry object and connect them through the standard socket interface (e.g., feed a custom node into the `Pattern`, `Normal`, or `Custom Ramp` socket of Make Toon). Avoid modifying the LSCherry node groups themselves — instead build wrapper or extension nodes on top.

### What naming convention should custom extensions follow to avoid conflicts?

Prefix custom node groups with a project or studio namespace (e.g. `MyStudio.CustomRim`). LSCherry's own nodes use prefixes like `Core.`, `Post.`, and bare descriptive names. Avoid those prefixes in custom nodes.

---

## Long-Term Maintenance

### How is LSCherry maintained over time?

LSCherry is used in active Lvoxx productions, which means it undergoes ongoing QA. Bugs discovered in production are fixed, and new Blender versions are evaluated for compatibility on a regular basis.

### What happens if the project is abandoned?

Because LSCherry is open-source and `.blend`-embedded, all node groups remain fully functional as long as Blender itself supports the node types used. No external dependency or server is required at runtime.

### Should we pin to a specific LSCherry version for a shipped product?

Yes. For any shipped or archived product, record the exact LSCherry version used (visible from the collection name convention) and keep a copy of that release. This ensures the project can be reopened and reproduced years later without compatibility issues.
