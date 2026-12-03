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

![A gravity filtration setup with an inset showing sand held by the filter paper and water passing through it.](assets/gravity-filtration.png)

*Gravity filtration.* The inset connects the laboratory setup to the separation mechanism. The blue arrows show where the water goes.

![A book publishing workflow showing editorial decisions, parallel work, revision loops and distribution.](assets/book-publication.png)

*From a book idea to publication.* Solid arrows carry work forward. Dashed arrows show where an editorial decision sends it back for revision. Both illustrations are original ParaInk exports with Chinese labels.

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
