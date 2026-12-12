<div align="center">

<img src="assets/branding/paraink.svg" width="96" height="96" alt="ParaInk 标志：错层纸张上的手写字母 P，末端是一枚金色钢笔尖。">

# ParaInk

**用于绘制手绘风格科研示意图和流程图的 Codex 技能**

*手绘风格，代码复现。*

[![发布版本 v0.4.0][release-badge]][release] [![Codex 技能][skill-badge]](plugins/paraink/skills/paraink/SKILL.md) [![公开预览版][preview-badge]](CHANGELOG.md)

[安装](#在-codex-中安装) · [试一试](#试一试绘制第一张图) · [查看源码](plugins/paraink/)

[English](README.md) | [简体中文](README.zh-CN.md)

[release]: https://github.com/BrunelXian/ParaInk/releases/tag/v0.4.0
[release-badge]: https://img.shields.io/badge/Release-v0.4.0-426965?labelColor=495650
[skill-badge]: https://img.shields.io/badge/Codex_Skill-556B55
[preview-badge]: https://img.shields.io/badge/Public_Preview-80653D

</div>

## 1. 什么是 ParaInk？

ParaInk 是一项 Codex 技能，可将科学概念和工作流程绘制成可编辑的图示。你可以用文字描述绘图需求，也可以提供已有插图作为参考。借助随图交付的 Python 渲染脚本和 JSON 配置，可以继续修改或复现插图。

<p>
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/principles/principles-grid-zh-CN-light.png"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/principles/principles-stack-zh-CN-light.svg">
    <img src="assets/readme/principles/principles-grid-zh-CN-light.svg" alt="四张卡片分别以弹簧模型、贝塞尔叶形、四种绘图方式和可编辑 SVG，说明科学表达清晰、审美克制、灵活创作与可复现输出。">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: ParaInk 的四项核心优势。
科学表达清晰：同一理想线性弹簧承受载荷 F 和 2F，分别用绿色圆点和赭色菱形标记。载荷与伸长量关系图上对应的点表示载荷加倍时，相对于无载状态的伸长量也加倍。图中标有“示意”。
审美克制：钢笔笔尖与淡蓝色叶缘相接，锚点与切线手柄标示出叶缘的贝塞尔曲线。
灵活创作：根据文字描述作图、绘制流程、依据参考图重绘或细化已有插图。
可复现输出：render.py 和 figure.json 共同生成 figure.svg，图中的叶形带有可编辑的锚点。
四张卡片用于说明产品能力，图中曲线为科学示意，并非实验数据。
-->

**不添加 AI 生图水印。** ParaInk 通过代码渲染 SVG，导出时不会添加图像生成模型的水印。

## 2. ParaInk 能做什么？

### ParaInk 如何工作

<p align="center">
  <a href="assets/readme/workflow-zh-CN-light.png"><picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/readme/workflow-mobile-zh-CN-dark.svg">
    <source media="(max-width: 767px)" srcset="assets/readme/workflow-mobile-zh-CN-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-zh-CN-dark.svg">
    <img src="assets/readme/workflow-zh-CN-light.svg" width="1060" alt="ParaInk 依次完成评估、补全、设计、渲染、复审和交付。复审通过后直接交付可编辑的 SVG 和源码，只有需要修改时才返回设计。">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: ParaInk 如何工作
1 评估文字、流程或参考图。2 补全缺失的关键信息。3 设计构图，梳理图形关系。
4 用 Python 和 JSON 渲染插图。5 按实际阅读尺寸复审成图。6 交付可编辑的 SVG 和源码。
复审通过后沿实线直接交付。仅在需要修改时，沿“按需修订”虚线从复审返回设计，重新渲染并复审。
-->

### A. 文本生成图片 — 重力过滤

这条示例提示词描述了过滤装置，并要求用剖面图说明滤纸如何截留砂粒。

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/gravity-filtration-after-zh-CN-light.png"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/comparisons/gravity-filtration-prompt-stack-zh-CN-light.png">
    <img src="assets/readme/comparisons/gravity-filtration-prompt-asymmetric-zh-CN-light.png" alt="输入是示例提示词：请用 ParaInk 绘制沙水混合物的重力过滤示意图。展示过滤装置，并用滤纸剖面说明砂粒如何被截留，水又如何透过滤纸。成图展示了完整装置和滤纸剖面。">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: 输入栏为根据定稿内容整理的教学提示词。成图展示了重力过滤装置，局部剖面显示砂粒被滤纸截留，水透过滤纸后流入烧杯。 -->

### B. 参考图片重绘 — 森林交换

提供一张已有的科学示意图，ParaInk 可以保留其中的关键科学关系，以克制的手绘风格重新绘制。

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/comparisons/forest-exchange-comparison-asymmetric-zh-CN-light.png"><picture>
    <source media="(max-width: 767px)" srcset="assets/readme/comparisons/forest-exchange-comparison-stack-zh-CN-light.png">
    <img src="assets/readme/comparisons/forest-exchange-comparison-asymmetric-zh-CN-light.png" alt="森林冠层交换的英文参考图与 ParaInk 中文重绘图，对照展示辐射、潜热与感热通量以及风速剖面。">
  </picture></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: 本例以已有的森林冠层交换示意图为输入。参考图保留英文标注，ParaInk 依据其中的科学关系重新绘图，并使用中文标注。文字描述与参考图是两种独立的绘图起点。 -->

## 3. 安装与快速入门

从安装 ParaInk 开始，绘制你的第一张可编辑科研插图。

<p align="center">
  <a href="https://raw.githubusercontent.com/BrunelXian/ParaInk/refs/heads/main/assets/readme/quick-start/water-cycle-zh-CN-light.png"><img src="assets/readme/quick-start/water-cycle-zh-CN-light.svg" width="1024" alt="安装、提问、创建：在 Codex 中安装 ParaInk，用文字描述水循环，得到可编辑的 SVG 插图及配套的 Python 源码和 JSON 配置。"></a>
</p>

<!-- AGENT-READABLE DIAGRAM SUMMARY: 这是一张使用流程示意图。终端窗口代表安装；对话框展示描述需求、修改草图或完善想法三种提问方式；成图描绘降雨、溪流汇入湖泊和湖水蒸发，旁边列有 Python 源码和 JSON 配置。 -->

### 在 Codex 中安装

请使用命令行支持以下插件命令的 Codex 客户端。

```sh
codex plugin marketplace add BrunelXian/ParaInk --ref main
codex plugin add paraink@paraink-preview
```

要验证安装结果，请运行 `codex plugin list --marketplace paraink-preview --json`，确认 `paraink@paraink-preview` 的状态为 `installed: true` 和 `enabled: true`。

### 试一试：绘制第一张图

新建一个 Codex 对话，粘贴下面的提示词。

> 请用 ParaInk 绘制水循环示意图，以克制的手绘风格表现蒸发、凝结、降水和径流。请交付可编辑的 SVG 插图，以及用于复现该图的 Python 源码和 JSON 配置文件。

你可以在同一对话中用自然语言继续提出修改要求。

如需调整并重新生成插图，可以编辑 JSON 配置并重新运行 Python 渲染脚本。运行脚本和查看插图需要合适的 Python 环境和 SVG 查看器。字体和查看器可能影响文字间距。发表前请核查图中的科学假设、测量值和结论。

## 4. 作者与贡献

**作者与维护者：** [BrunelXian](https://github.com/BrunelXian)

欢迎开发者通过 [Pull Requests](https://github.com/BrunelXian/ParaInk/pulls) 改进代码和文档。贡献记录见 [GitHub Contributors](https://github.com/BrunelXian/ParaInk/graphs/contributors)。

欢迎科研人员用真实科研绘图任务测试 ParaInk。你可以通过 [GitHub Issues](https://github.com/BrunelXian/ParaInk/issues) 提出建议，或报告绘图错误、容易引起误解的科学表达及兼容性问题。报告问题时，请尽量附上提示词、Codex 版本和可分享的示例。

## 5. 许可证

ParaInk 采用 [MIT License](LICENSE) 开源许可证。
