# 广告片设计制作中心

> 从「客户给一堆视频和 PPT」到「产出多套方案 → 选定 → 生成多平台分镜 prompt」的端到端工作流。

## 项目概述

这是 `/Users/app/Ads/` 的项目入口。`CLAUDE.md` 是给 Claude Code 的引导文件 —— 每次新会话开始时，Claude 会先读这个文件来理解项目结构和工作流。

**核心理念**：
- **吸收而非翻译**：原 `ai-video-generator-claude-main/` 仓库只做一件事（输入概念 → 输出 Seedance 2.0 prompt）。这只能覆盖广告片流程的最末端（分镜生成）
- **本项目扩展成端到端**：客户材料 → 需求理解 → 方向引导 → 方案对比 → 资产 prompt → 分镜 prompt → 声音设计 → 多平台变体
- **三层 skill 架构**（8 工作流 + 14 品类 + 5 共享资源）

---

## 快速开始

### 启动方式

| 用户说 | 触发 skill |
|---|---|
| "我有新项目"、"分析这个 PPT/视频" | `00-intake` |
| "做品牌 TVC"、"做抖音 30s"、"做 SaaS launch" | `02-concept` |
| "做产品 hero shot"、"做 KV 动态化" | `02-concept` → `13-product-showcase` |
| "转 Sora prompt"、"转可灵 prompt" | `14-platform-adapter` |
| "分析这段视频的调性" | `00-intake` |

### 完整工作流

```
客户材料 → 00-intake → 01-discovery → 02-concept → 03-platform-router
         → 04-asset-prompt → 05-storyboard → 06-audio-design → 07-multi-platform
```

每个 skill 都有清晰的输入、行为、输出。在工作流中被前一个触发后自动进入下一个。

---

## 端到端 8 步流程（含报价）

```
客户材料 → 00-intake → 01-discovery → 02-concept（粗估价格区间）
         → 03-platform-router → 04-asset-prompt → 05-storyboard
         → 06-audio-design → 07-multi-platform
                            ↓
                       08-pricing（选定概念 + 平台后出正式报价单）
```

| 步骤 | Skill | 输入 | 输出 |
|---|---|---|---|
| 1 | **00-intake** 客户材料接收 | 视频/PPT/图片/文字 brief | `briefs/{项目}/01-intake.md` + 项目目录 |
| 2 | **01-discovery** 引导式方向探寻 | 项目 brief | `briefs/{项目}/02-discovery.md`（5-8 个关键问答） |
| 3 | **02-concept** 多方案生成与比较 | discovery 结果 | `briefs/{项目}/03-concepts.md`（3 套方案）+`selected.md` · 每套附**价格区间（粗估）** |
| 4 | **03-platform-router** 平台路由 | 选定方案 | `briefs/{项目}/04-platform.md`（平台规格表） |
| 5 | **04-asset-prompt** 视觉资产 prompt | 方案 + 平台 | `briefs/{项目}/05-asset-prompts.md`（MJ/Flux/SD 三平台） |
| 6 | **05-storyboard** 分镜生成 | 资产 + 平台 | `briefs/{项目}/06-storyboard.md`（镜头表 + 多平台 prompt） |
| 7 | **06-audio-design** 声音设计 | 分镜 | `briefs/{项目}/07-audio.md`（BGM + SFX + 旁白） |
| 8 | **07-multi-platform** 多平台变体 | 主分镜 + 平台清单 | `briefs/{项目}/08-platform-variants.md`（9:16/1:1/16:9 派生） |
| **·** | **08-pricing** 报价单 | discovery+selected+platform+assets+storyboard | `briefs/{项目}/04-quote.md`（3 档套餐 + 行项 + 条款） |

---

## 23 个 Skill 索引

### 工作流层（9 个 · 编排完整流程）

| 编号 | Skill | 触发词 |
|---|---|---|
| 00 | **00-intake** 客户材料接收 | "我有新项目"、"分析 PPT" |
| 01 | **01-discovery** 引导式方向探寻 | "探索方向"、"问问题" |
| 02 | **02-concept** 创意方案生成与比较 | "做方案"、"出概念"、"3 套方案" · 每套带价格区间 |
| 03 | **03-platform-router** 平台路由 | "投抖音/小红书/视频号" |
| 04 | **04-asset-prompt** 视觉资产 prompt | "生成产品图"、"KV"、"Midjourney" |
| 05 | **05-storyboard** 分镜生成 | "出分镜"、"写镜头"、"Seedance prompt" |
| 06 | **06-audio-design** 声音设计 | "BGM"、"SFX"、"配乐" |
| 07 | **07-multi-platform** 多平台变体 | "做 9:16"、"做 1:1"、"派生变体" |
| 08 | **08-pricing** 报价单生成 | "出报价单"、"做报价"、"quote this"、"算一下多少钱" |

### 品类层（14 个 · prompt 模板，被 05-storyboard 调用）

**本地化原 10 个**：
| 编号 | Skill | 用途 |
|---|---|---|
| 01 | **01-viral-hook** | 爆款短视频 / TikTok / Reels |
| 02 | **02-saas-launch** | SaaS 产品发布 / App 演示 |
| 03 | **03-personal-brand** | 创始人 IP / KOL / 意见领袖 |
| 04 | **04-course-promo** | 课程推广 / 教练项目 / Webinar |
| 05 | **05-faceless-channel** | 无脸频道 / 旁白驱动 / b-roll |
| 06 | **06-luxury-aesthetic** | 高端品牌 / 奢侈品 / 极简美学 |
| 07 | **07-before-after** | 前后对比 / 变身 / 装修揭示 |
| 08 | **08-testimonial-story** | 客户证言 / 案例研究 / 社会认同 |
| 09 | **09-ai-avatar** | AI 数字人 / 虚拟形象 / Avatar |
| 10 | **10-podcast-visual** | 播客切片 / 音频可视化 / 高光集锦 |

**新增 4 个广告片专项**：
| 编号 | Skill | 用途 |
|---|---|---|
| 11 | **11-brand-tvc** | 品牌 TVC / 形象片 / 15s-3min 长片 |
| 12 | **12-ecommerce-feed** | 电商信息流 / 抖音电商 / 巨量 |
| 13 | **13-product-showcase** | 产品展示 / KV 动态化 / 主图视频 |
| 14 | **14-platform-adapter** | 多平台 prompt 转换器（元 skill） |

### 共享资源层（9 个 · `_shared/`）

**创意/技术向（5 个 · 原项目已有）**：
- `camera-vocabulary.md` — 镜头词汇中英对照
- `lighting-vocabulary.md` — 灯光词汇 + 色温
- `sound-vocabulary.md` — 声音设计词汇
- `platform-comparison.md` — 9 大 AI 视频平台对照
- `brand-tropes.md` — 20+ 品牌调性套路

**报价/合同向（4 个 · 新增 · 纯 AI 辅助模型 v2.0）**：
- `pricing-tiers.md` — 3 档套餐定义（Essential 700-1,000 / Standard 1,400-2,000 / Premium 2,500-3,500 RMB）
- `compute-rates.md` — AI 工具单位成本（图像/视频/音频/AI 演员）
- `service-rates.md` — 人工服务费率（17 角色 × 内部/外部档）
- `payment-terms.md` — 合同条款模板（付款分期 / IP归属 / 改稿政策 / 税率）

> **模型说明**：v2.0 纯 AI 辅助模型相比 v1.0 真人实拍，**价格压缩 10-15 倍**，**交付时间压缩 3 倍**。原 Essential 7-10 万 → 700-1,000 元；Standard 14-20 万 → 1,400-2,000 元；Premium 25-35 万 → 2,500-3,500 元。

---

## AI 视频平台速查

| 平台 | 最佳用途 | 时长 | 分辨率 | 风格 |
|---|---|---|---|---|
| **Seedance 2.0 / Higgsfield** | 电影感、复杂 BGM | 4-15s | 720p | 技术英文 |
| **可灵 1.6（Kling）** | 国产场景、1080p | 5-10s | 1080p | 中文 + 运镜英文 |
| **即梦 3.0（Jimeng）** | 抖音、极快 | 5-15s | 1080p | 极短中文 |
| **Sora** | 长叙事、电影感 | 5-60s | 1080p | 自然语言 |
| **Veo 2/3** | 物理真实、4K | 5-8s | 4K | 技术英文 |
| **Runway Gen-3** | 强 motion control | 4-10s | 1080p | 技术英文 |
| **Pika** | 创意特效 | 4-10s | 1080p | 简短 |
| **Luma Dream Machine** | 自然相机运动 | 4-10s | 1080p | 自然语言 |

详细平台语法差异、负面词清单、决策树见 `skills/14-platform-adapter/SKILL.md`。

---

## 投流平台速查（与 AI 平台分开）

| 平台 | 时长 | 比例 | 字幕安全区 |
|---|---|---|---|
| 抖音 | 6-30s | 9:16 | 上下各留 15% |
| 小红书 | 5-15s | 3:4 / 1:1 | 下留 20% |
| 视频号 | 15-60s | 9:16 / 16:9 | 上下各留 10% |
| 朋友圈 | 6-15s | 1:1 / 4:5 | 周边留 8% |
| YouTube Shorts | 5-60s | 9:16 | 上下各留 10% |
| YouTube 长视频 | 30-180s | 16:9 | 下留 15% |
| 官网头图 | 10-30s | 16:9 / 21:9 | 居中 |
| 户外大屏 | 15-30s | 9:16 / 21:9 | 居中 |

详细见 `skills/03-platform-router/SKILL.md`。

---

## 项目结构

```
/Users/app/Ads/
├── CLAUDE.md                 # ← 你正在读
├── README.md                 # 使用手册（给团队/客户）
├── install.py                # Skill 安装器
│
├── skills/                   # 22 个 skill 集合
│   ├── 00-intake/            # 工作流层（8 个）
│   ├── 01-discovery/
│   ├── ... (00-07)
│   ├── _genres/              # 品类层（14 个）
│   │   ├── 01-viral-hook/
│   │   ├── ... (01-14)
│   └── _shared/              # 共享资源（5 个）
│
├── briefs/                   # 客户项目档案
│   └── YYYYMMDD-{客户}/
│       ├── 01-intake.md
│       ├── 02-discovery.md
│       ├── 03-concepts.md
│       ├── 03-concepts.selected.md
│       ├── 04-platform.md
│       ├── 05-asset-prompts.md
│       ├── 06-storyboard.md
│       ├── 07-audio.md
│       └── 08-platform-variants.md
│
├── projects/                 # 进行中的项目
│   └── AI01/                 # 晶新AI 智能接单业务助理
│       └── materials/        # 客户原始材料
│
├── outputs/                  # 最终交付物
├── references/               # 案例库 / 风格参考
│   └── case-studies/
│
├── ai-video-generator-claude-main/   # 原仓库（只读参考，不动）
├── 晶新AI智能接單業務助理_260615.pptx  # 客户原文件
└── Weixin Videos*.mp4                # 客户原文件
```

---

## 客户材料处理

- **视频**：`ffmpeg` 抽 5-10 张关键帧 → Read 图像，调性分析
- **PPTX**：`unzip` + Python 解析 `ppt/slides/slide*.xml` 提取 `<a:t>` 文本
- **图片**：直接 Read，风格描述
- **文字 brief**：直接结构化

详细命令见 `skills/00-intake/SKILL.md`。

---

## 当前进行中的项目

### AI01 · 晶新AI 智能接单业务助理

**客户原文件**（`projects/AI01/materials/`）：
- `晶新AI智能接單業務助理_260615.pptx` — 产品介绍
- `AI業務助理廣告文案_90秒.docx` — 90 秒广告文案
- `Weixin Videos2026-06-30_*.mp4` — 微信视频参考

**任务**：跑完整 8 步流程，产出一套可用的分镜 prompt。

---

## 关键设计决策

1. **中文为主 + 英文术语保留**：用户说中文，但 `dolly` / `f/1.4` / `key light` / `Steadicam` 等关键术语保留英文
2. **每个品类 skill 末尾有「平台适配」章节**：同一品类可发到 Seedance/可灵/即梦/Sora/Veo/Runway
3. **14-platform-adapter 是元 skill**：把其他 skill 的 prompt 一键转换格式
4. **00-intake 是入口**：所有项目都从接收材料开始
5. **品牌调性套路独立成 `_shared/brand-tropes.md`**：20+ 品牌（Apple/蒂芙尼/蔚来/老乡鸡/蜜雪冰城 等）可参考

---

## 注意事项

- **不修改** `ai-video-generator-claude-main/`（原仓库作只读参考）
- **不删除** 客户原文件（`projects/AI01/materials/` 内的）
- 每个项目的所有中间文件落到 `briefs/YYYYMMDD-{客户}/` 下
- 最终交付物放 `outputs/`
- 风格参考和竞品分析放 `references/case-studies/`

---

## 验证清单

跑通完整 8 步流程后，最终在 `briefs/20260630-晶新AI/` 下应该有 8 个文件：

- [x] `01-intake.md`（PPT 提取的 brief）
- [x] `02-discovery.md`（关键问答记录）
- [x] `03-concepts.md`（3 套方案）+ `03-concepts.selected.md`（选定）
- [x] `04-platform.md`（平台决策）
- [x] `05-asset-prompts.md`（资产 prompt）
- [x] `06-storyboard.md`（分镜 + 多平台 prompt）
- [x] `07-audio.md`（声音）
- [x] `08-platform-variants.md`（多平台变体）

每个 SKILL.md 在被触发时应能独立工作；完整流程跑通无报错；最终分镜 prompt 包含具体时间码、镜头运动、灯光、声音。

---

## 团队协作

- **客户对接**：从 `00-intake` 触发
- **设计协作**：从 `02-concept` 触发（客户提供 brief）
- **制作团队**：从 `05-storyboard` 触发（已有选定方案）
- **投放优化**：从 `12-ecommerce-feed` / `07-multi-platform` 触发

每个 skill 的输出文档都是可交接的中间产物，团队成员可基于上一环节的文档继续工作。
