<div align="center">

<img src="assets/branding/paraink.svg" width="96" height="96" alt="ParaInk logo: a hand-lettered P with a gold pen nib on layered paper">

# ParaInk

**A Codex Skill for Hand-drawn Scientific & Workflow Diagrams**

*Hand-drawn by design. Reproducible by code.*

[![Release v0.4.0][release-badge]][release] [![Codex Skill][skill-badge]](plugins/paraink/skills/paraink/SKILL.md) [![Public Preview][preview-badge]](CHANGELOG.md)

[Installation](#install-in-codex) · [Try it](#try-it--your-first-figure) · [Explore source](plugins/paraink/)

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

### A. Scientific Schematics

Turn a scientific description into a clear, editable illustration.

> **Example prompt**<br>Use ParaInk to draw a gravity filtration setup for separating sand from water. Show the glass stirring rod, funnel, filter paper, support stand and receiving beaker. Add a close-up showing sand grains retained by the filter paper while water passes through. Use restrained hand-drawn strokes and keep the science accurate.

[![Gravity filtration apparatus with a filter-paper close-up showing sand retained as water passes through into a beaker.](assets/readme/comparisons/gravity-filtration-after.png)](https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-after.png)

<!-- AGENT-READABLE DIAGRAM SUMMARY: The example prompt describes the finished gravity filtration schematic. A glass rod guides the sand–water mixture into the supported funnel. The inset shows retained sand grains and water passing through the filter paper. -->

### B. Mechanism Diagrams

Organize complex scientific mechanisms into readable visual relationships.

> **Example prompt**<br>Use ParaInk to illustrate energy and momentum exchange in a forest canopy. Include direct and diffuse solar radiation, reflected radiation, longwave radiation, latent and sensible heat fluxes, wind speed, and soil heat flux. Organize the processes clearly across the canopy, preserve the scientific relationships, and use a restrained hand-drawn style. Mark conceptual profiles as schematic.

[![Forest canopy showing radiation, latent and sensible heat fluxes, and soil heat flux, with schematic wind-speed and soil-temperature profiles.](assets/readme/comparisons/forest-exchange-after.png)](https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-after.png)

<!-- AGENT-READABLE DIAGRAM SUMMARY: The example prompt describes the finished forest canopy diagram. Radiation arrows and two heat-flux branches sit above the trees. The wind-speed and soil-temperature profiles are marked schematic, and an arrow shows heat flux into the soil. -->

### C. How ParaInk works

The filtration sketch follows six stages, including a visual check of the filter detail before delivery.

<p align="center">
  <img src="assets/readme/workflow.svg" width="600" alt="A filtration sketch moves through Assess, Complete, Design, Render, Critique and Deliver.">
</p>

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
