# FAQ — Security Concern

---

## Open-Source & Licensing

### What is the license for LSCherry?

LSCherry is free and open-source. The license details are available in the [LSCherry GitHub repository](https://github.com/lvoxx/LSCherry). You are responsible for reviewing the license before using it in a commercial or redistributed project.

### Can I use LSCherry in a commercial project?

Refer to the license in the repository. LSCherry is used in Lvoxx's own commercial productions and is designed to be production-safe, but always verify the specific license terms for your use case.

### Can I distribute materials or projects that contain LSCherry node groups?

Node groups embedded in a `.blend` file are part of Blender's standard data format. Distribution terms depend on the LSCherry license — check the repository for the current license text.

---

## Add-on Safety (LSPotato)

### Is LSPotato safe to install?

LSPotato is open-source and available on GitHub. Before installing any Blender add-on, you can review its source code in the repository. Download only from the [official LSPotato releases page](https://github.com/lvoxx/LSPotato/releases) to avoid tampered builds.

### Does LSPotato connect to the internet?

LSPotato 1.x.x fetches LSCherry release files from GitHub when you click **Get** in the panel. It does not transmit personal data — it only downloads published release assets. LSPotato 2.x.x uses local automatic node generation and does not require a network request.

### Does LSCherry or LSPotato collect telemetry or usage data?

No. Neither LSCherry nor LSPotato collects or transmits usage data.

### How do I verify the integrity of a downloaded LSCherry release?

Download releases from the [official GitHub releases page](https://github.com/lvoxx/LSCherry/releases). GitHub provides SHA checksums and the source is publicly auditable. Avoid downloading from third-party mirrors.

---

## File & Asset Security

### Can LSCherry node groups contain malicious code?

LSCherry consists entirely of Blender node groups — they are shader data, not executable scripts. Node groups cannot run arbitrary code. The risk surface is limited to the LSPotato add-on (Python), which is open-source and reviewable.

### Are there Python scripts embedded in LSCherry `.blend` files?

No. LSCherry releases contain only node group data. Any Python scripts are part of the separate LSPotato add-on.

### I received a LSCherry file from a third party. Is it safe?

Blender `.blend` files can contain Python scripts that auto-run on open. LSCherry itself does not ship such scripts, but a third-party-modified `.blend` could. Enable **Edit → Preferences → Save & Load → Auto Run Python Scripts** only for files you trust. When opening an unknown file, disable auto-run first.
