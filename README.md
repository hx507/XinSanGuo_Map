# XinSanGuo_Map · 《新三国》地理约束研究

[中文](#中文) | [English](#english)

---

## 中文

本研究对 2010 年电视剧**《新三国》**的地理设定进行系统化整理与求解。规则全集提取自 B 站系列视频**「三国杀up锐评新三国」**（271 集 commentary，UP主：折棒）的 AI 中文字幕，每条规则均标注可回溯的出处（剧集编号 + 行号范围），并区分两类来源：

- **【剧】**：电视剧中展示的地理设定
- **【纠】**：UP主指出的真实地理纠正 / 剧内矛盾

在规则全集基础上，构建了 **T² 环面求解器**（`solver_t2.py`，scipy 约束优化）——仅满足【剧】类约束，将全剧地理关系拟合到环面拓扑上——并配套 Three.js 三维可视化与地图输出。

### 仓库内容

| 路径 | 说明 |
|---|---|
| `geographic_constraints.md` | 地理约束规则全集（含逐条出处） |
| `solver_t2.py` / `plot_t2_3d.py` | T² 环面求解器与 3D 绘图 |
| `visualization/` | Three.js 静态可视化站点（GitHub Pages） |
| `map_*.png` | 求解结果地图 |
| `Danmu/` | 282 个 B 站弹幕 XML（逐集，BV 号命名） |
| `Subtitle/` | 271 个 AI 生成中文字幕 SRT（逐集） |
| `bak/` | 分析文件备份 |

### 交互式可视化

**https://hx507.github.io/XinSanGuo_Map/** （GitHub Pages，需仓库启用 Pages）

### 数据来源与致谢

字幕与弹幕数据来自 B 站「三国杀up锐评新三国」系列视频，版权归原 UP主（折棒）及各弹幕用户所有。本项目属于研究/评论性质的二次分析；原始数据仅作研究用途保留，不作商业再分发。

### 许可

本仓库代码与分析文档采用 **MITNC-1.1**（MIT + No Capture License，source-available，非 OSI 开源）许可，详见 [LICENSE](LICENSE)；许可证模板来自 [the-shop/mitnc](https://github.com/the-shop/mitnc)。`Danmu/` 与 `Subtitle/` 为第三方原始数据，权利保留如上。

---

## English

This project systematizes and solves the **geographic constraints of the 2010 TV series "New Three Kingdoms" (《新三国》)**. The complete rule set was extracted from the AI-generated Chinese subtitles of the Bilibili commentary series **"三国杀up锐评新三国"** (271 episodes, creator: 折棒). Every rule carries a traceable citation (episode number + line range) and is tagged by source:

- **[剧]** — geography as shown within the series
- **[纠]** — real-world geographic corrections / in-universe contradictions noted by the creator

On top of the rule set, a **T² torus solver** (`solver_t2.py`, scipy constrained optimization) fits all in-series geographic constraints onto a torus topology, accompanied by a Three.js 3D visualization and map output.

### Repository contents

| path | description |
|---|---|
| `geographic_constraints.md` | the complete geographic-constraint rule set (with per-rule citations) |
| `solver_t2.py` / `plot_t2_3d.py` | T² torus solver and 3D plotting |
| `visualization/` | static Three.js visualization site (GitHub Pages) |
| `map_*.png` | solver output maps |
| `Danmu/` | 282 Bilibili danmaku (bullet-comment) XML files, per episode (named by BV id) |
| `Subtitle/` | 271 AI-generated Chinese subtitle SRT files, per episode |
| `bak/` | backups of the analysis files |

### Interactive visualization

**https://hx507.github.io/XinSanGuo_Map/** (GitHub Pages; requires Pages enabled on the repo)

### Data sources & attribution

Subtitle and danmaku data originate from the Bilibili series "三国杀up锐评新三国"; rights belong to the original creator (折棒) and the respective danmaku authors. This project is secondary analysis for research/commentary purposes; the raw third-party data is retained for research use only and is not redistributed commercially.

### License

Code and analysis documents are licensed under **MITNC-1.1** (MIT + No Capture License, source-available, not OSI open source) — see [LICENSE](LICENSE); license template from [the-shop/mitnc](https://github.com/the-shop/mitnc). `Danmu/` and `Subtitle/` are third-party raw data with rights retained as above.