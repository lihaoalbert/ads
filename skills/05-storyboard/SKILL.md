---
name: ad-storyboard
description: 基于资产 prompt + 选定方案 + 平台策略，调用 _genres 品类 skill 模板，拆解每个镜头（时间码/画面/镜头运动/灯光/声音/资产引用），翻译成多平台 prompt。这是核心 skill。在 04-asset-prompt 完成后触发。
---

# 05 · 分镜生成 (Storyboard)

> **核心 skill**。所有前序 skill 的输出都在这一步汇聚。

## 触发条件
- 04-asset-prompt 完成后
- 用户说"出分镜"、"拆镜头"、"做分镜表"

## 第一步：加载上下文

读取：
- `briefs/{项目}/selected.md`（调性、核心概念、关键镜头列表）
- `briefs/{项目}/04-platform.md`（主分镜规格）
- `briefs/{项目}/05-asset-prompts.md`（资产清单）
- `skills/_shared/camera-vocabulary.md`（镜头词汇）
- `skills/_shared/lighting-vocabulary.md`（灯光词汇）
- `skills/_shared/sound-vocabulary.md`（声音词汇）
- `skills/_shared/platform-comparison.md`（平台 prompt 风格）

## 第二步：选择品类

根据 `selected.md` 的核心概念，**从 `_genres/` 选对应品类**：

| 核心概念 | 选品类 |
|---|---|
| 品牌调性、TVC、形象片、15s+ 电影感 | `genre-brand-tvc` |
| 电商、信息流、抖音/巨量/朋友圈、转化导向 | `genre-ecommerce-feed` |
| 产品展示、KV 动态化、5-15s 产品视频 | `genre-product-showcase` |
| 爆款、TikTok、Reels、4-15s 留人 | `genre-viral-hook` |
| SaaS、App、UI、效率 | `genre-saas-launch` |
| 创始人 IP、个人品牌、生活方式 | `genre-personal-brand` |
| 课程、培训、教练项目 | `genre-course-promo` |
| 无脸频道、旁白驱动、stock-footage 感 | `genre-faceless-channel` |
| 奢侈品、高端、极简 | `genre-luxury-aesthetic` |
| 改造对比、揭示、glam up | `genre-before-after` |
| 客户证言、案例、社会认同 | `genre-testimonial-story` |
| AI 数字人、虚拟主播 | `genre-ai-avatar` |
| 播客可视化、音频→视频 | `genre-podcast-visual` |

加载对应 `_genres/XX/SKILL.md`，按其模板拆解。

**复杂项目可叠加**（如品牌 TVC + 客户证言 → 用 `genre-brand-tvc` 主结构 + `genre-testimonial-story` 元素）。

## 第三步：时间线拆解

根据 discovery 的目标时长，按品类模板拆：

| 总时长 | 镜头数建议 | 每个镜头时长 |
|---|---|---|
| 5-15s | 3-5 个 | 2-5s |
| 15-30s | 5-8 个 | 3-5s |
| 30-60s | 8-12 个 | 4-6s |
| 60-180s | 12-20 个 | 5-10s |
| 3min+ | 20+ 个 | 6-15s |

**前 2 秒是命门**（参考 `genre-viral-hook` 的 hook arsenal）：
- 必须有强开场（pattern interrupt / curiosity gap / dopamine trigger）
- 必须按品类 hook 模式，不能用通用开场

## 第四步：每个镜头的字段

```markdown
## 分镜 #N · 时间 {MM:SS}-{MM:SS}

**画面**（中文）：{一段话描述这个镜头看到什么}

**镜头运动**（英文）：{camera-vocabulary.md 的术语}
- 运镜：{dolly in / orbit / static / ...}
- 景别：{wide / medium / close-up / macro / ...}
- 构图：{rule of thirds / center / low angle / ...}
- 焦距：{f/1.4 / f/8 / ...}

**灯光**（英文）：{lighting-vocabulary.md 的术语}
- 主光：{key light from upper left / ...}
- 辅光：{fill from right / ...}
- 风格：{high-key / low-key / golden hour / ...}

**声音**（英文）：{sound-vocabulary.md 的术语}
- BGM：{风格 + BPM}
- SFX：{bass hit at 2.0s / whoosh at 3.5s / ...}
- VO：{如有，含脚本}

**资产引用**：`@asset-1, @asset-3`

**调性关键词**：`premium, minimalist, refined, ...`

**Seedance 2.0 prompt**:
```
{完整 prompt，15-25 行}
```

**可灵 prompt**:
```
{中文为主，运镜词保留英文}
```

**即梦 prompt**:
```
{极短，< 80 字}
```

**Sora prompt**（如适用）:
```
{电影感自然语言}
```
```

## 第五步：Seedance 2.0 prompt 写法（最丰富）

```markdown
[时间码] [主体] [动作] [场景] [光线] [声音]

EXAMPLE (5-8s dolly in on product):

Slow dolly in from 2 meters to 30 centimeters over 4 seconds, premium
black ceramic water bottle centered on polished obsidian surface, soft
key light from upper left casting long shadow, fill light from camera
right, rim light catching water droplets on surface, f/1.4 shallow
depth of field with bokeh background, warm color grading 3200K,
subtle volumetric light with visible dust particles in air.

Sound: ambient room tone at 0.0s, sub-bass swell building from 0.5s
to 3.0s, hard bass impact at 3.0s synced with product reveal, soft
reverb tail from 3.5s to 5.0s.

@image1 as product reference
```

## 第六步：写入 storyboard.md

`briefs/{项目}/06-storyboard.md`：

```markdown
# 分镜 · {项目名}

**项目**：{项目名}
**日期**：YYYY-MM-DD
**主分镜**：{平台} · {比例} · {时长}
**总镜头数**：{N}
**品类模板**：{genre-xxx}

## 故事弧

{1 段话描述整个广告片的故事/情绪曲线}
- 开场（0:00-0:02）：{hook 类型}
- 建立（0:02-0:05）：{建立场景/人物}
- 发展（0:05-{X}）：{铺垫}
- 揭示（{X}-{Y}）：{关键点}
- 收尾（{Y}-{Z}）：{CTA / 品牌 / 留白}

## 镜头列表

| # | 时间 | 画面摘要 | 运镜 | 景别 | 资产 |
|---|---|---|---|---|---|
| 1 | 0:00-0:02 | {画面} | {运镜} | {景别} | @asset-1 |
| 2 | 0:02-0:05 | ... | ... | ... | ... |

---

## 分镜 #1 · 0:00-0:02 · 开场 hook

{按第四步结构填充}

---

## 分镜 #2 · 0:02-0:05 · ...

{按第四步结构填充}

---

{重复到最后一个镜头}

---

## 分镜 #N · {MM:SS}-{MM:SS} · 结尾

{按第四步结构填充}

---

**下一步**：进入 06-audio-design 设计完整声音。
```

## 第七步：建议下一步

> ✅ 分镜完成，共 {N} 个镜头，存到 `briefs/{项目}/06-storyboard.md`
> 每个镜头包含 3 个平台 prompt：Seedance 2.0（详细）/ 可灵（中文）/ 即梦（极短）
> 下一步：进入 `06-audio-design` 设计 BGM/SFX/VO 完整声音方案

## 关键工具
- `Read`：加载所有前序 + 共享词表 + 品类 skill
- `Write`：写 storyboard

## 关键原则

1. **前 2 秒是命门** — hook 必须强开场
2. **每个镜头都有声音** — 即使只是 ambience
3. **资产引用要明确** — 用 `@asset-N` 形式
4. **3 个平台都写** — 客户可能临时换平台
5. **时间码精确** — 0.1s 精度
6. **保持品类调性** — 不漂移到其他调性
7. **不要堆砌镜头** — 30s 视频 5-8 个镜头是合理的
8. **每个镜头独立可执行** — 不依赖上下文也能拍/生成

## 注意事项
- 镜头数要合理（30s 5-8 个，不是 30 个）
- 每个镜头的 Seedance prompt 要**至少 8-15 行**（丰富的镜头词）
- 可灵 prompt 要**中文为主 + 关键英文术语**
- 即梦 prompt 要**极短**（< 80 字）
- 时间码从 `0:00` 开始，不用 `00:00`
- VO 要单独标注[BGM 渐弱] / [BGM 恢复]
