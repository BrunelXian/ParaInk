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

These two redraws show how a change in scale or layout can make a scientific diagram easier to read.

### A. Refine scientific schematics

Both drawings show gravity filtration. The redraw pairs the apparatus with a cross-section of the filter paper.

<p align="center">
  <strong>Before</strong><br>
  <a href="assets/readme/comparisons/gravity-filtration-before.png"><img src="assets/readme/comparisons/gravity-filtration-before.png" width="360" alt="A funnel holds the residue on filter paper while drops of filtrate fall into a flask."></a>
</p>

<p align="center">
  <strong>After</strong><br>
  <a href="assets/readme/comparisons/gravity-filtration-after.png"><picture>
    <source media="(max-width: 600px)" srcset="assets/readme/comparisons/gravity-filtration-mobile.png">
    <img src="assets/readme/comparisons/gravity-filtration-after.png" width="838" alt="A sand–water mixture runs down a glass rod into a funnel. A circular inset shows sand retained on the paper and water passing through.">
  </picture></a>
</p>

*In the close-up, gold grains stay on one side of the paper while blue arrows trace the water through it.*

### B. Restructure mechanism diagrams

The wider forest diagram gives radiation, heat exchange and wind their own space along the canopy, with soil heat transfer below.

<p align="center">
  <strong>Before</strong><br>
  <a href="assets/readme/comparisons/forest-exchange-before.png"><img src="assets/readme/comparisons/forest-exchange-before.png" width="360" alt="Radiation arrows, vertically labelled heat fluxes and a wind profile sit above the trees. A soil temperature profile sits below."></a>
</p>

<p align="center">
  <strong>After</strong><br>
  <a href="assets/readme/comparisons/forest-exchange-after.png"><picture>
    <source media="(max-width: 600px)" srcset="assets/readme/comparisons/forest-exchange-mobile.png">
    <img src="assets/readme/comparisons/forest-exchange-after.png" width="838" alt="Radiation arrows span the left canopy. Two labelled resistance diagrams and a wind profile sit to the right, above a separate soil layer.">
  </picture></a>
</p>

*Horizontal labels identify the two heat fluxes. Only the latent heat branch includes surface resistance (rₛ).*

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
