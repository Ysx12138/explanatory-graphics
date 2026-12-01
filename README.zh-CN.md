# Explanatory Graphics（新瑞士 × Data-Ink 解释性信息图技能）

一套基于**新瑞士编辑风（Neo-Swiss Editorial）**与 **Edward Tufte 数据墨水（Data-Ink）**原则的 Agent Skill，内置 **6 大类、共 23 种完全去业务化的纯抽象解释性信息图模板**。

[English README](./README.md)

![Explanatory Graphics 首页与图型索引](./assets/preview-cover.png)

## 它解决什么问题

AI 画解释图最容易做出“廉价模板感”：四个空心方框连箭头、卡片里套卡片、圆角状态胶囊、假终端红绿灯、大红大绿对比。

这个 Skill 用一套可执行的设计底线替代它：
- **用数据代替框线**：用 38 条细线经过门控收束成 14 条，而不是画四个方框写“输入 → 过滤 → 输出”；
- **极克制视觉体系**：纸白 `#ffffff` + 墨黑 `#0a0a0a` 四级灰度 + **唯一陶土橙强调色 `#c2532a`**，零阴影、零渐变、零圆角徽章、零假界面；
- **全抽象可复用模板**：23 张交互式 SVG 图表已剥离一切具体业务/行业故事，左栏只写明「这种图适合表达什么规律」与「视觉如何编码」，可直接注入你的真实数据使用；
- **叙事节奏微动效（演完即静置）**：杜绝永动机 `sin(t)` 晃动与外挂扫屏光点；按图型本质采用「过程重演、机械拆解/焦点阅读、Before→After 状态形变、蒙特卡洛实时抽样」四大引擎，滚入视口演完因果后**完全静止 4.8–5.0 秒供精准读数**，悬停立即锁定终态，顶栏支持 `Motion: On / Static` 一键切回完整静态印刷版。

![置信带蒙特卡洛抽样与蜂群落定预览](./assets/preview-motion.png)

![状态转移弧图实拍预览](./assets/preview-state.png)

## 收录的 23 种图形分类

| 类别 | 适用本质 | 包含图型 |
| :--- | :--- | :--- |
| **I. 流向与筛选** | 从哪来、经过何处、拦下多少、去往哪里 | 线束图 · 桑基图 · 冲积图 · 分叉树 |
| **II. 时间** | 何时发生、停顿空窗多长、密布与衰减 | 刻度时间轴 · 泳道图 · 条形码图 · 衰减曲线 · 地层图 |
| **III. 比较** | 前后差多少、两条件跨度、同刻度异形 | 斜率图 · 哑铃图 · 小多图 · 点阵单位图 |
| **IV. 结构** | 纵向解耦、核与外围、稀疏耦合、剖面厚度 | 爆炸分层图 · 同心环/轨道图 · 邻接矩阵 · 剖面图 |
| **V. 规模与比例** | 真实面积倍差、离散计数、二维条件切分 | 嵌套方块 · 象形单位图 · 马赛克图 |
| **VI. 状态与不确定性** | 分支与回流、平均数背后的长尾、波动收敛边界 | 状态转移弧图 · 蜂群图 · 置信带 |

## 安装方式

直接克隆到全局或项目级 `.agents/skills/` 目录即可被支持 `SKILL.md` 的 Agent（Antigravity / Claude Code / Codex / OpenCode 等）自动识别加载：

```bash
# 全局安装（所有项目可用）
git clone https://github.com/Ysx12138/explanatory-graphics.git ~/.agents/skills/explanatory-graphics

# 或仅在当前仓库使用
git clone https://github.com/Ysx12138/explanatory-graphics.git <your-repo>/.agents/skills/explanatory-graphics
```

## 本地预览 23 图索引手册

无需任何前端构建工具，启动静态服务后在浏览器打开 `index.html`（另附 [examples/motion-prototype.html](./examples/motion-prototype.html) 为 3 图叙事动效节奏独立示例）：

```bash
python3 -m http.server 8766 --directory templates
# 浏览器打开 http://localhost:8766/index.html
```

## 模板拼装与校验脚本

如果修改了 `templates/categories/cat-*.html` 中的任意片段，运行内置脚本即可重拼 `templates/index.html`，并自动校验 23 张图完整性、零重复 ID 与内联脚本语法（需 Node.js）：

```bash
python3 scripts/build_catalog.py
# 仅运行静态体检、不改写文件：
python3 scripts/build_catalog.py --check-only
```
