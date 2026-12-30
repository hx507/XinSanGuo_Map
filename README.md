# XinSanGuo_Map · 《新三国》地理约束研究

**🔗 交互可视化 / Interactive visualization: https://hx507.github.io/XinSanGuo_Map/**

**中文** — 对 2010 年电视剧《新三国》地理设定的系统化研究：规则全集提取自 B 站「三国杀up锐评新三国」系列（271 集）的 AI 中文字幕，每条规则标注出处（剧集 + 行号），区分【剧】剧中设定与【纠】真实地理纠正；以 scipy 构建 T² 环面求解器拟合剧中地理关系，配套 Three.js 可视化。目录：`geographic_constraints.md`（规则全集）· `solver_t2.py`（求解器）· `visualization/`（Pages 站点）· `Danmu/`、`Subtitle/`（逐集原始数据，282 / 271 集）。

**English** — Systematic study of the geographic constraints of the 2010 TV series *New Three Kingdoms*: the rule set is extracted from the AI-generated Chinese subtitles of the 271-episode Bilibili series「三国杀up锐评新三国」, each rule carrying an episode+line citation and tagged [剧] in-series setting vs [纠] real-world correction; a scipy T²-torus solver fits the in-series geography, with a Three.js visualization. Contents: `geographic_constraints.md` (rules) · `solver_t2.py` (solver) · `visualization/` (Pages site) · `Danmu/`, `Subtitle/` (per-episode raw data, 282 / 271).

**Data / 数据** — Subtitles & danmaku from the Bilibili series © 折棒 and respective commenters; kept for research-based secondary analysis, not commercial redistribution.

**License / 许可** — Code & analysis docs: [MITNC-1.1](LICENSE) (MIT + No Capture, source-available; template: [the-shop/mitnc](https://github.com/the-shop/mitnc)).
