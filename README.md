<div align="center">

<img src="assets/branding/paraink.svg" width="96" height="96" alt="ParaInk logo: a hand-lettered P with a gold pen nib on layered paper">

# ParaInk

**A Codex Skill for Hand-drawn Scientific & Workflow Diagrams**

*Hand-drawn by design. Reproducible by code.*

[![Release v0.4.0][release-badge]][release] [![Codex Skill][skill-badge]](plugins/paraink/skills/paraink/SKILL.md) [![Public Preview][preview-badge]](CHANGELOG.md)

[Installation](https://github.com/BrunelXian/ParaInk/blob/v0.4.0/README.md#install-in-codex) · [Try it](https://github.com/BrunelXian/ParaInk/blob/v0.4.0/README.md#try-it) · [Explore source](plugins/paraink/)

[release]: https://github.com/BrunelXian/ParaInk/releases/tag/v0.4.0
[release-badge]: https://img.shields.io/badge/Release-v0.4.0-426965?labelColor=495650
[skill-badge]: https://img.shields.io/badge/Codex_Skill-556B55
[preview-badge]: https://img.shields.io/badge/Public_Preview-80653D

</div>

## 1. What is ParaInk?

ParaInk is a Codex skill for turning scientific ideas and workflows into editable diagrams. Start with a description or an existing figure. The Python renderer and JSON configuration let you revise the drawing and reproduce it later.

<p>
  <a href="assets/readme/principles/principles-grid.svg"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/principles/principles-stack.svg">
    <img src="assets/readme/principles/principles-grid.svg" alt="Four ParaInk principles illustrated by a spring model, a Bézier leaf, drawing methods and an editable SVG.">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: ParaInk's four core strengths.
Scientific Clarity: on the same ideal linear spring, a green circle marks F and an ochre diamond marks 2F. Matching points on the load–extension line show that doubling the static load doubles the extension from the unloaded length. The plot is labelled “Schematic”.
Aesthetic Restraint: a pen meets a pale blue leaf. An anchor and its tangent handles show how the Bézier curve shapes the leaf's edge.
Flexible Creation: describe a figure in words, map a workflow, redraw a reference image or refine an existing drawing.
Reproducible Output: render.py and figure.json together produce figure.svg, shown as a leaf with editable anchors.
These cards illustrate product capabilities. No experimental data are plotted.
-->

## 2. What Can ParaInk Do?

### A. Refine scientific schematics

The [original gravity filtration diagram](assets/readme/comparisons/gravity-filtration-before.png) labels the residue and filtrate. The [redraw](assets/readme/comparisons/gravity-filtration-after.png) adds a cross-section of the filter paper beside the apparatus.

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-comparison-asymmetric.png"><picture>
    <source media="(max-width: 600px)" srcset="assets/readme/comparisons/gravity-filtration-comparison-stack.png">
    <img src="assets/readme/comparisons/gravity-filtration-comparison-asymmetric.png" width="838" alt="Gravity filtration before and after. The redraw adds a close-up of sand caught on the filter paper as water passes through.">
  </picture></a><br>
  <sub><a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-comparison-asymmetric.png">View full-size image</a> · <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-comparison-stack.png">View full-size mobile layout</a></sub>
</p>

*In the [filter-paper detail](assets/readme/comparisons/gravity-filtration-mobile.png), blue arrows cross the paper while sand grains stay on its upper face.*

### B. Restructure mechanism diagrams

The [original forest exchange diagram](assets/readme/comparisons/forest-exchange-before.png) places several vertical labels above the trees. The [redraw](assets/readme/comparisons/forest-exchange-after.png) groups radiation, heat exchange and wind from left to right along the canopy.

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-comparison-asymmetric.png"><picture>
    <source media="(max-width: 600px)" srcset="assets/readme/comparisons/forest-exchange-comparison-stack.png">
    <img src="assets/readme/comparisons/forest-exchange-comparison-asymmetric.svg" width="838" alt="Forest exchange before and after. The redraw aligns two labelled heat-flux branches between the radiation arrows and the wind profile.">
  </picture></a><br>
  <sub><a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-comparison-asymmetric.png">View full-size image</a> · <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-comparison-stack.png">View full-size mobile layout</a></sub>
</p>

*The [two heat-flux branches](assets/readme/comparisons/forest-exchange-mobile.png) share aerodynamic resistance (rₐ), and only the latent heat branch includes surface resistance (rₛ).*

### C. How ParaInk works

The filtration sketch follows six stages, including a visual check of the filter detail before delivery.

<p align="center">
  <img src="assets/readme/workflow.svg" width="600" alt="A filtration sketch moves through Assess, Complete, Design, Render, Critique and Deliver.">
</p>

## Install in Codex

Use a Codex client whose CLI offers `codex plugin marketplace add`. Run these commands from any working directory.

```sh
codex plugin marketplace add BrunelXian/ParaInk --ref main
codex plugin add paraink@paraink-preview
codex plugin list --marketplace paraink-preview --json
```

In the last command's output, look for `paraink@paraink-preview` with `installed: true` and `enabled: true`. Start a new Codex chat and ask it to use ParaInk. The repository marketplace installs the skill and its style guide. The gallery images live outside the plugin package.

## Try it

- Use ParaInk to illustrate how gravity filtration separates sand from water.
- Use ParaInk to draw a water-treatment process from intake to storage.
- Use ParaInk to redraw my attached diagram, preserving its labels and connections.

## Outputs and preview scope

For a new figure, ParaInk defaults to editable SVG. Keep the accompanying Python renderer and JSON configuration to reproduce it. Change labels, colors and layout settings in the JSON, then run the figure's renderer. A figure may include a separate Python file for its illustrations.

Version 0.4.0 guides Codex through inspecting a rendered preview and revising it when the change improves readability or scientific clarity. Rendering needs a suitable Python environment and preview tools on the machine running Codex. Text metrics can vary with the fonts and SVG viewer. Review scientific assumptions, measurements and conclusions before using a figure in a publication.

If a connection is misleading, a label is hard to read, or installation fails, please include the prompt, Codex version and a shareable example in a [GitHub issue](https://github.com/BrunelXian/ParaInk/issues).

The plugin and example images are available under the [MIT License](LICENSE).
