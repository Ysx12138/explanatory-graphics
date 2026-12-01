# Explanatory Graphics（新瑞士 × Data-Ink 解释性信息图技能）

一套基于**新瑞士编辑风（Neo-Swiss Editorial）**与 **Edward Tufte 数据墨水（Data-Ink）**原则的 Agent Skill，内置 **6 大类、共 23 种去业务化的纯抽象解释性信息图模板**与克制叙事动效体系。

[English README](./README.md)

![Explanatory Graphics 首页与 23 图索引](./assets/preview-cover.png)

## 它解决什么问题

AI 画解释图最容易做出“廉价模板感”：四个空心方框连箭头、卡片里套卡片、圆角状态胶囊、假终端红绿灯、大红大绿对比。

**Explanatory Graphics** 用一套可执行的设计底线替代它：
- **用数据代替框线**：用 38 条细线经过门控收束成 14 条，而不是画四个方框写“输入 → 过滤 → 输出”；
- **极克制视觉体系**：纸白 `#ffffff` + 墨黑 `#0a0a0a` 四级灰度 + **唯一陶土橙强调色 `#c2532a`**，零阴影、零渐变、零圆角徽章、零假界面；
- **全抽象可复用模板**：23 张交互式 SVG 图表已剥离一切具体业务与行业故事，左栏只写明「这种图适合表达什么规律」与「视觉如何编码」，可直接注入你的真实数据使用；
- **克制叙事微动效（演完即静置）**：杜绝永动机 `sin(t)` 晃动、面积扭曲与外挂扫屏光点；按图型本质采用四大叙事动效引擎，滚入视口演完因果后**完全静止 4.8–5.0 秒供精准读数**。

## 四大叙事动效引擎

| 引擎 | 核心理念 | 适用图型 |
| :--- | :--- | :--- |
| **1. 过程重演** | 按因果时序生长或层叠铺开（`0.3–2.4s`），随后**彻底静置 `4.8–5.0s`** 供读数。 | 线束图 · 桑基图 · 冲积图 · 分叉树 · 刻度轴 · 泳道图 · 条形码 · 衰减曲线 · 地层图 |
| **2. 状态形变与有序清点** | 从 `Before` 基准平滑展开至 `After` 数值，或按 `X 宽 → Y 高 → 0% 空缺` 有序切分。 | 斜率图 · 哑铃图 · 小多图 · 点阵单位 · 嵌套方块 · 象形单位 · 马赛克图 |
| **3. 机械拆解与焦点阅读** | 等轴测平面平稳拉开露出垂直针脚，或安静逐列聚光带你读完依赖矩阵。 | 爆炸分层 · 同心环/轨道 · 邻接矩阵 · 剖面图 |
| **4. 蒙特卡洛采样与稀疏事件** | 真实上下边界**绝对静止**，定时生成渐隐随机采样曲线，直观对比散乱与收敛。 | 置信带 · 蜂群图 · 稀疏单次状态流转 |

全部模板内置**悬停锁死定格**（鼠标移入查数立即锁在完整静置态）、支持系统 `prefers-reduced-motion: reduce`，并在顶栏提供纯文字 **`Motion: On / Static`** 开关一键切换为完整静态印刷版（`resetFn()`）。

![置信带蒙特卡洛采样与蜂群落定预览](./assets/preview-motion.png)

![爆炸分层静置印刷态实拍预览](./assets/preview-state.png)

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

## 触发用法示例

安装后，直接用自然语言让 Agent 调用该 Skill，例如：
- *“用 `explanatory-graphics` 画一张线束图，展示 40 条候选策略经过风控阈值后仅 12 条通过的筛选过程。”*
- *“把这张泛滥的方框连箭头架构图，重画成新瑞士风的爆炸分层图和邻接矩阵。”*
- *“帮我用蒙特卡洛置信带对比方案 A 与方案 B 连续 30 天的波动收敛差距。”*

## 本地预览

无需任何前端构建工具，在仓库根目录启动静态服务即可同时查看完整 23 图索引页与 3 图独立动效标杆页：

```bash
python3 -m http.server 8766
# 全 23 图索引手册：
#   http://localhost:8766/templates/index.html
# 3 图独立动效节奏样板（过程重演 / 机械拆解 / 蒙特卡洛采样）：
#   http://localhost:8766/examples/motion-prototype.html
```

## 模板拼装与校验脚本

如果修改了 `templates/categories/cat-*.html` 中的任意片段，运行内置脚本即可重拼 `templates/index.html`，并自动校验 23 张图完整性、零重复 ID 与内联脚本语法（需 Node.js）：

```bash
python3 scripts/build_catalog.py
# 仅运行静态体检、不改写文件：
python3 scripts/build_catalog.py --check-only
```

## 目录结构

```text
explanatory-graphics/
├── SKILL.md                    # 核心入口：工作流与 23 图选型路由
├── README.md / README.zh-CN.md # 中英文文档
├── LICENSE                     # MIT 开源协议
├── assets/                     # 实测预览截图
├── examples/
│   └── motion-prototype.html   # 3 图叙事动效节奏独立样板
├── references/
│   ├── aesthetic-rules.md      # 新瑞士 × Data-Ink × 叙事动效规范
│   └── taxonomy-23.md          # 23 种图型选型与视觉编码矩阵
├── templates/
│   ├── index.html              # 完整 23 图交互索引与 __EG_MOTION__ 调度器
│   ├── tokens-and-grid.css     # 配色变量、12 栏瑞士网格与展板样式
│   └── categories/             # 可按类独立复用的 6 份源码片段
└── scripts/
    └── build_catalog.py        # 重拼 index.html 与 ID/JS 静态检查脚本
```

## 开源协议

[MIT](./LICENSE)
