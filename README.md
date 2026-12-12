<div align="center">

<img src="assets/branding/paraink.svg" width="96" height="96" alt="ParaInk logo: a hand-lettered P with a gold pen nib on layered paper">

# ParaInk

**A Codex Skill for Hand-drawn Scientific & Workflow Diagrams**

*Hand-drawn by design. Reproducible by code.*

[![Release v0.4.0][release-badge]][release] [![Codex Skill][skill-badge]](plugins/paraink/skills/paraink/SKILL.md) [![Public Preview][preview-badge]](CHANGELOG.md)

[Installation](#install-in-codex) · [Try it](#try-it--your-first-figure) · [Explore source](plugins/paraink/)

[English](README.md) | [简体中文](README.zh-CN.md)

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

**No AI image-generation watermarks.** ParaInk's code-based SVG renderer does not add image-model watermarks to its output.

## 2. What Can ParaInk Do?

### How ParaInk Works

<p align="center">
  <a href="assets/readme/workflow.png"><picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/readme/workflow-mobile-dark.svg">
    <source media="(max-width: 767px)" srcset="assets/readme/workflow-mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-dark.svg">
    <img src="assets/readme/workflow.svg" width="1060" alt="ParaInk follows six stages from Assess through Complete, Design, Render and Critique to Deliver. Only figures that need revision return from Critique to Design.">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: How ParaInk Works
1 Assess the text, workflow or reference. 2 Complete missing details. 3 Design the visual relationships.
4 Render with Python and JSON. 5 Critique the figure at reading size. 6 Deliver the editable SVG and source files.
The solid arrow leads directly from Critique to Deliver when the figure is ready.
The dashed “Revise if needed” arrow returns from Critique to Design only for revisions, followed by Render and Critique again.
-->

### A. Text to Figure — Gravity Filtration

This example prompt describes the apparatus and asks for a close-up of the filter paper.

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-after.png"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/comparisons/gravity-filtration-prompt-stack.png">
    <img src="assets/readme/comparisons/gravity-filtration-prompt-asymmetric.png" alt="Before — Example prompt: Use ParaInk to draw gravity filtration of sand and water. Show the apparatus and a filter-paper close-up explaining how sand is retained while water passes through. After — The full apparatus and a filter-paper cross-section.">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The Before panel contains a teaching prompt based on the finished figure. The After panel shows the apparatus and the filter paper retaining sand as water passes into the beaker. -->

### B. Image to Figure — Forest Exchange

Provide an existing scientific diagram, and ParaInk can redraw it in a restrained hand-drawn style while preserving its essential scientific relationships.

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-comparison-asymmetric.png"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/comparisons/forest-exchange-comparison-stack.png">
    <img src="assets/readme/comparisons/forest-exchange-comparison-asymmetric.png" alt="Before — Forest canopy reference diagram. After — ParaInk redraw with radiation, latent and sensible heat fluxes, and wind speed arranged across the canopy.">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: Image to Figure uses an existing diagram as input. ParaInk reconstructs the forest canopy exchanges from that reference. This example and the text-input filtration example demonstrate two independent ways to start a figure. -->

## 3. Installation & Quick Start

From installation to your first editable scientific figure.

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/quick-start/water-cycle.png"><img src="assets/readme/quick-start/water-cycle.svg" width="1024" alt="Install ParaInk in Codex, ask it to draw the water cycle, and receive an editable SVG with Python and JSON source files."></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: Install → Ask → Create illustrates a typical workflow. A Codex terminal represents installation. A chat bubble shows how to describe a figure, revise a sketch or develop an idea. The example SVG traces rain, runoff into a lake and evaporation, with Python and JSON files alongside it. -->

### Install in Codex

Use a Codex client whose CLI supports the following plugin commands.

```sh
codex plugin marketplace add BrunelXian/ParaInk --ref main
codex plugin add paraink@paraink-preview
```

To verify the installation, run `codex plugin list --marketplace paraink-preview --json` and look for `paraink@paraink-preview` with `installed: true` and `enabled: true`.

### Try it — Your first figure

Paste this prompt into a new Codex chat.

> Use ParaInk to draw the water cycle. Show evaporation, condensation, precipitation and runoff in a restrained hand-drawn scientific illustration. Deliver an editable SVG with reproducible Python and JSON source files.

Ask for changes in the same chat using everyday language.

To reproduce the figure, edit the JSON and rerun the Python renderer. You’ll need a suitable Python environment and an SVG viewer. Text spacing can vary with the fonts and viewer. Check scientific assumptions, measurements and conclusions before publication.

## 4. Author & Contributing

**Author & Maintainer:** [BrunelXian](https://github.com/BrunelXian)

We welcome [pull requests](https://github.com/BrunelXian/ParaInk/pulls) from developers who want to improve ParaInk. See the [contributors page](https://github.com/BrunelXian/ParaInk/graphs/contributors) for the contribution history.

Researchers are invited to test ParaInk on real scientific problems. Use [GitHub Issues](https://github.com/BrunelXian/ParaInk/issues) to suggest improvements or report drawing errors, misleading scientific details, or compatibility problems. For bug reports, include your prompt, Codex version and a shareable example when possible.

## 5. License

ParaInk is released under the [MIT License](LICENSE).
