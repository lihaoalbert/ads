# 广告片设计制作中心

> **AI 驱动的端到端广告片工作流。** 客户给一堆视频和 PPT，我们产出多套方案 → 选定 → 生成多平台分镜 prompt。

![status](https://img.shields.io/badge/status-active-brightgreen) ![skills](https://img.shields.io/badge/skills-23-blue) ![platforms](https://img.shields.io/badge/platforms-9-purple) ![pricing](https://img.shields.io/badge/pricing-v2.0_(pure_AI)-orange)

---

## 这是什么

`/Users/app/Ads/` 是一个**广告片设计制作中心**，把 23 个 AI skill 组成 3 层架构：

```
┌─────────────────────────────────────────────────────────────┐
│  Layer 1 · 工作流层 (9 个 skill)                            │
│  00-intake → 01-discovery → 02-concept → 03-platform      │
│  → 04-asset-prompt → 05-storyboard → 06-audio → 07-multi  │
│  → 08-pricing                                            │
└─────────────────────────────────────────────────────────────┘
                              ↓ 调用
┌─────────────────────────────────────────────────────────────┐
│  Layer 2 · 品类层 (14 个 skill)                            │
│  10 个本地化 + 4 个新增（brand-tvc / e-commerce-feed /    │
│  product-showcase / platform-adapter）                      │
└─────────────────────────────────────────────────────────────┘
                              ↓ 引用
┌─────────────────────────────────────────────────────────────┐
│  Layer 3 · 共享资源 (9 个文件)                             │
│  创意/技术向 5 + 报价/合同向 4（v2.0 纯 AI 模型）         │
└─────────────────────────────────────────────────────────────┘
```

---

## 它能做什么

| 你想做 | 触发什么 |
|---|---|
| 新项目：客户给了 PPT/视频/文字 brief | `00-intake` → `01-discovery` → `02-concept` ... |
| 出 3 套创意方案比较 | `02-concept` |
| 写 30s 抖音信息流广告 | `02-concept` → `12-ecommerce-feed` |
| 做品牌 30s 形象片 | `02-concept` → `11-brand-tvc` |
| 做 SaaS App 演示视频 | `02-concept` → `02-saas-launch` |
| 做产品主图视频 / KV 动态化 | `13-product-showcase` |
| 创始人/KOL 个人 IP 内容 | `03-personal-brand` |
| 课程/培训推广 | `04-course-promo` |
| 客户证言 / 案例研究 | `08-testimonial-story` |
| 高端品牌 / 奢侈品 | `06-luxury-aesthetic` |
| 前后对比 / 变身 / 装修揭示 | `07-before-after` |
| 数字人 / 虚拟形象 | `09-ai-avatar` |
| 播客切片 / 高光集锦 | `10-podcast-visual` |
| 爆款短视频 / TikTok | `01-viral-hook` |
| 无脸频道 / 旁白驱动 | `05-faceless-channel` |
| 把一份 prompt 转其他平台 | `14-platform-adapter` |

---

## 9 大 AI 视频平台支持

| 平台 | 最佳用途 |
|---|---|
| **Seedance 2.0 / Higgsfield** | 电影感、复杂 BGM、多资产引用（@image1/@video1/@audio1） |
| **可灵 1.6（Kling）** | 国产场景、1080p、亚洲人/中国场景好 |
| **即梦 3.0（Jimeng）** | 抖音生态、极快、UGC 感 |
| **Sora** | 长叙事、电影感、5-60s |
| **Veo 2/3** | 物理准确（液体/玻璃/火）、4K、原生音 |
| **Runway Gen-3** | 强 motion control、不支持原生音 |
| **Pika** | 创意特效 |
| **Luma Dream Machine** | 自然相机运动 |
| **Midjourney Video** | 与 MJ 图一致 |

**完整平台语法差异 / 负面词 / 决策树**：见 `skills/14-platform-adapter/SKILL.md`。

---

## 端到端工作流（9 步，含报价）

```
客户材料
  ↓
00-intake 客户材料接收（识别视频/PPT/图片/文字）
  ↓
01-discovery 引导式方向探寻（5-8 个关键问答）
  ↓
02-concept 多方案生成与比较（3 套方向，每套附价格区间）
  ↓
03-platform-router 平台路由与分镜策略
  ↓
04-asset-prompt 视觉资产 prompt（MJ/Flux/SD）
  ↓
05-storyboard 分镜生成（核心：调用品类层 skill）
  ↓
06-audio-design 声音设计（BGM/SFX/旁白）
  ↓
07-multi-platform 多平台变体（9:16/1:1/16:9 派生）
  ↓
08-pricing 报价单（3 档套餐 + 行项 + 条款）  ← 新增
  ↓
最终交付物
```

每个 step 都有独立 SKILL.md，触发词清晰，可单独使用。

### 报价模型 v2.0（纯 AI 辅助）

**核心特征**：

- **100% AI 生成**（无真人演员、无棚拍）— Seedance 2.0 Pro / Veo 3 / Sora / GPT Image 2 / Suno / ElevenLabs
- **交付时间压缩 3 倍**（Standard 档 7-10 工作日）
- **价格压缩 10-15 倍**（Essential ¥12,000 / Standard ¥19,898 / Premium ¥28,000）

**3 档套餐**（含 6% 增值税）：

| 档位 | 价格 | 主分镜 | 平台派生 | AI 角色 | 交付 |
|---|---|---|---|---|---|
| Essential | ¥12,000 | ≤30s | 1 | ≤2 | 3-5 工作日 |
| **Standard** ⭐ | **¥19,898** | ≤60s | 3 | ≤5 | 7-10 工作日 |
| Premium | ¥28,000 | ≤180s | 5 | ≤10 | 15-20 工作日 |

详细行项、付款条款、IP 归属、改稿政策见 `skills/08-pricing/SKILL.md`。

---

## 安装

### 默认：项目内（已就绪）

项目内 `/Users/app/Ads/skills/` 已经有全部 23 个 skill。无需任何操作即可在 Claude Code 中使用。

```bash
cd /Users/app/Ads
python3 install.py --list   # 查看所有 skill
```

### 全局安装（可选）

要把 skill 安装到 `~/.claude/skills/` 让所有项目都能用：

```bash
python3 install.py --global
```

### 选择性安装

```bash
python3 install.py --workflow-only          # 只装 8 个工作流 skill
python3 install.py --genres-only            # 只装 14 个品类 skill
python3 install.py --select 05-storyboard   # 装单个 skill
python3 install.py --select 02-concept --select 11-brand-tvc  # 装多个
python3 install.py --dest /custom/path      # 装到自定义路径
python3 install.py --global --force         # 覆盖已有（不询问）
```

---

## 项目结构

```
/Users/app/Ads/
├── CLAUDE.md                 # Claude Code 项目入口
├── README.md                 # 本文件
├── install.py                # Skill 安装器
│
├── skills/                   # 23 个 skill 集合
│   ├── 00-intake/            # 工作流层（9 个）
│   ├── 01-discovery/
│   ├── 02-concept/
│   ├── 03-platform-router/
│   ├── 04-asset-prompt/
│   ├── 05-storyboard/        # 核心：分镜生成
│   ├── 06-audio-design/
│   ├── 07-multi-platform/
│   ├── 08-pricing/           # 报价单（v2.0 纯 AI 模型）
│   ├── _genres/              # 品类层（14 个）
│   │   ├── 01-viral-hook/
│   │   ├── 02-saas-launch/
│   │   ├── ... (14 个)
│   └── _shared/              # 共享资源（9 个）
│       ├── camera-vocabulary.md         # 创意/技术向
│       ├── lighting-vocabulary.md
│       ├── sound-vocabulary.md
│       ├── platform-comparison.md
│       ├── brand-tropes.md
│       ├── pricing-tiers.md             # 报价/合同向（v2.0）
│       ├── compute-rates.md             # AI 工具单价
│       ├── service-rates.md             # 人工费率
│       ├── payment-terms.md             # 合同条款
│       └── company-info.md              # 公司联系信息模板
│
├── briefs/                   # 客户项目档案（不提交）
│   └── YYYYMMDD-{客户}/
│       ├── 01-intake.md
│       ├── 02-discovery.md
│       ├── 03-concepts.md
│       ├── 03-concepts.selected.md
│       ├── 04-platform.md
│       ├── 05-asset-prompts.md
│       ├── 06-storyboard.md
│       ├── 07-audio.md
│       ├── 08-platform-variants.md
│       └── 04-quote.md     # 报价单（v2.0）
│
├── projects/                 # 进行中的项目（不提交）
│   └── AI01/                 # 晶新AI 智慧接單業務助理
│       └── materials/
│
├── outputs/                  # 最终交付物
├── references/               # 案例库 / 风格参考
│   └── case-studies/
│
├── ai-video-generator-claude-main/   # 原仓库（只读参考）
├── 晶新AI智能接單業務助理_260615.pptx
└── Weixin Videos*.mp4
```

> **`briefs/` 和 `projects/` 不提交**（含客户机密材料），由 `.gitignore` 屏蔽。

---

## 使用示例

### 例 1：完整跑一个项目

```bash
# 在 Claude Code 中：
# "我有新项目，分析 /Users/app/Ads/projects/AI01/materials/ 里的材料"

# 触发 00-intake → 输出 briefs/20260630-晶新AI/01-intake.md
# 触发 01-discovery → 问 5-8 个关键问题
# 触发 02-concept → 生成 3 套方案
# ... 8 步全部跑完
```

### 例 2：只做分镜（客户提供完整 brief）

```bash
# "做 30s 抖音信息流广告，客户是 X 品牌，3 个卖点：A/B/C，目标受众 25-35 女性"
# 触发 02-concept → 12-ecommerce-feed → 05-storyboard
```

### 例 3：单平台 prompt 转换

```bash
# "这个 Seedance prompt 帮我转成可灵和 Sora 版本"
# 触发 14-platform-adapter
```

### 例 4：风格参考

```bash
# "我想做类似蒂芙尼广告的感觉"
# 触发 06-luxury-aesthetic + _shared/brand-tropes.md
```

---

## 核心理念

1. **不只做分镜** — 覆盖客户对接 → 概念 → 资产 → 镜头 → 声音 → 多平台的完整流程
2. **多方案并行** — 任何概念生成都出 3 套方向供选择（情绪向/故事向/产品向）
3. **多平台覆盖** — 同一品类适配 Seedance/可灵/即梦/Sora/Veo/Runway/Pika/Luma 9 大平台
4. **中文为主 + 英文术语保留** — 用户用中文交流，但 `dolly` / `f/1.4` / `key light` / `Steadicam` 保留英文
5. **结构化输出** — 每个 step 都有标准化 markdown 文档，团队可交接
6. **本地化 + 新增** — 原 10 个 skill 中文本地化，新增 4 个广告片专项

---

## 客户原文件（只读）

不要修改或删除：

- `晶新AI智能接單業務助理_260615.pptx` — 客户的产品介绍
- `AI業務助理廣告文案_90秒.docx` — 客户 90 秒广告文案
- `Weixin Videos2026-06-30_*.mp4` — 客户微信视频参考
- `ai-video-generator-claude-main/` — 原 GitHub 仓库（作只读参考）

---

## 路线图

- [x] **9 个工作流 skill**（含 08-pricing）
- [x] 14 个品类 skill（10 本地化 + 4 新增）
- [x] **9 个共享资源**（5 创意/技术 + 4 报价/合同）
- [x] 端到端流程文档
- [x] install.py 改造
- [x] **端到端验证（晶新AI 完整 9 步 + 报价单）**
- [x] **v2.0 纯 AI 报价模型**（压缩 10-15 倍）
- [ ] 案例库（references/case-studies/）
- [ ] Web UI / Dashboard（可选）

### 当前项目状态

**AI01 · 晶新AI 智慧接單業務助理** — 已交付

- 完整 8 步创意 → 制作流程跑通
- 报价单 v1.0 已发出（Standard 档 ¥19,898 · 7-10 工作日）
- 报价单 PDF（繁体版）：`briefs/20260630-晶新AI/outputs/QUO-20260630-AI01-晶新AI广告片报价单-TW.pdf`

---

## 贡献

修改任何 skill 的 SKILL.md 时注意：
- 保持中文为主 + 英文术语
- 保持「平台适配」章节在品类 skill 末尾
- 保持 8 步流程的输入/输出契约

---

## 许可

本项目是内部工具。
