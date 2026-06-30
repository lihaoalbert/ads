---
name: ad-platform-adapter
description: 把其他 skill 的 prompt 一键转换为各 AI 视频平台格式的元 skill。适用于 Seedance 2.0 / 可灵 1.6 / 即梦 3.0 / Sora / Veo 2-3 / Runway Gen-3 / Pika / Luma 之间的 prompt 转换、平台适配。触发词：platform adapter、prompt convert、translate prompt、seedance to kling、sora prompt、platform syntax、prompt format、平台适配、prompt 转换、平台语法。
---

# Platform Adapter · 多平台 Prompt 适配器

> 元 skill：把任意品类 skill（viral-hook / saas-launch / brand-tvc / ecommerce-feed 等）生成的 prompt 转换为目标 AI 视频平台的最佳格式。

## 触发场景

- 你有一个 Seedance 2.0 写好的 prompt，需要发到可灵/Sora/Veo
- 你有一个 Sora 长 prompt，需要拆成 Seedance 短段
- 你需要在多平台 A/B test
- 客户指定了特定平台但你习惯写 Seedance prompt

---

## 9 大 AI 视频平台速查

| 平台 | 时长 | 分辨率 | 优势 | 限制 |
|---|---|---|---|---|
| **Seedance 2.0 / Higgsfield** | 4-15s | 720p | 完整镜头词汇、12 资产引用、电影感 | 720p 上限、单段 15s |
| **可灵 1.6（Kling）** | 5-10s | 1080p | 亚洲人/中国场景好、1080p | prompt < 150 字、运镜词有限 |
| **即梦 3.0（Jimeng）** | 5-15s | 1080p | 抖音生态、快、对中文友好 | 极简 prompt、运镜词少 |
| **Sora** | 5-60s | 1080p | 长叙事、自然语言、电影感 | 后期配音、慢 |
| **Veo 2/3** | 5-8s | 4K | 物理准确、原生音、4K | 短时长 |
| **Runway Gen-3** | 4-10s | 1080p | 强 motion control | 不支持原生音 |
| **Pika** | 4-10s | 1080p | 创意特效、风格化 | 写实度一般 |
| **Luma Dream Machine** | 4-10s | 1080p | 相机运动、自然 | 物理一般 |
| **Midjourney Video** | 5-10s | 1080p | 与 MJ 图一致 | 仅图生视频 |

---

## 平台语法差异

### Seedance 2.0
- **prompt 风格**：详细、技术、英文
- **结构**：`[subject] + [camera movement] + [lighting] + [mood] + [action details] + [sound direction]`
- **字数**：100-250 词最佳
- **资产引用**：`@image1` `@video1` `@audio1`（最多 9 图、3 视频、3 音频）
- **运镜词**：dolly / orbit / Steadicam / whip pan / snap zoom / rack focus / crane / tracking / tilt / pan 全部支持
- **灯光词**：key light / fill / rim / back / 3-point / Rembrandt / chiaroscuro / golden hour / blue hour / neon 全部支持
- **时码**：精确到 0.1s

### 可灵 1.6
- **prompt 风格**：中文为主 + 运镜词英文
- **结构**：`[中文场景描述] + [运镜词] + [风格] + [氛围]`
- **字数**：< 150 字
- **资产引用**：支持图生视频
- **运镜词**：`慢推` / `环绕` / `推拉` / `航拍` / `跟拍` / `固定` / `微移`（部分英文 dolly / orbit / tracking 通用）
- **灯光词**：弱化，主要靠场景和氛围词
- **时码**：弱化，少用 0.1s 精度

### 即梦 3.0
- **prompt 风格**：极短中文
- **结构**：`[主语] + [动作] + [场景] + [风格]`
- **字数**：< 80 字
- **资产引用**：支持图生视频
- **运镜词**：`推` / `拉` / `摇` / `移` / `固定`（极简）
- **灯光词**：弱化
- **时码**：不写

### Sora
- **prompt 风格**：自然语言叙事
- **结构**：像写分镜剧本，多段连续
- **字数**：50-500 词
- **资产引用**：支持图生视频、remix
- **运镜词**：自然语言描述（"camera slowly pushes in" 而非"dolly in"）
- **灯光词**：自然语言（"warm golden light from window"）
- **时码**：用 "at second X" 或 "in the first X seconds"
- **特殊**：后期配音，不在 prompt 中指定声音

### Veo 2/3
- **prompt 风格**：详细技术英文
- **结构**：与 Seedance 类似
- **字数**：100-300 词
- **资产引用**：支持图生视频
- **运镜词**：与 Seedance 几乎一致
- **灯光词**：与 Seedance 几乎一致
- **时码**：精确到 0.1s
- **特殊**：物理准确性最强（粒子、液体、火、布料）；原生音支持

### Runway Gen-3
- **prompt 风格**：详细技术英文
- **结构**：与 Seedance 类似
- **字数**：100-200 词
- **资产引用**：支持图生视频、风格参考
- **运镜词**：与 Seedance 类似
- **灯光词**：与 Seedance 类似
- **时码**：精确到 0.1s
- **特殊**：motion control 强（指定 motion brush）；不支持原生音

### Pika
- **prompt 风格**：简短描述
- **结构**：`[subject] + [action] + [style]`
- **字数**：< 100 词
- **特殊**：擅长创意特效

### Luma Dream Machine
- **prompt 风格**：自然语言
- **字数**：50-200 词
- **特殊**：相机运动自然

### Midjourney Video
- **prompt 风格**：MJ prompt 风格
- **字数**：与 MJ 图 prompt 接近
- **特殊**：仅图生视频

---

## 转换工作流

### 步骤 1：识别源平台与目标平台

- 源 prompt 来自哪个品类 skill？
- 目标平台是什么？
- 转换目的是什么（生成、备份、A/B test）？

### 步骤 2：提取核心要素

无论源 prompt 怎么写，提取以下核心要素：

```
SUBJECT（主体）：[谁/什么在画面中]
ACTION（动作）：[主体做什么]
CAMERA（镜头）：[如何框 + 如何动]
LIGHTING（灯光）：[光源、色温、方向]
ENVIRONMENT（环境）：[背景、场景、空间]
STYLE（风格）：[电影感、纪录片、动画等]
SOUND（声音）：[BGM、SFX、VO]
TIMING（时码）：[关键节点在第几秒]
```

### 步骤 3：按目标平台重写

把核心要素按目标平台的语法、字数、风格重新组装。

### 步骤 4：检查负面词与平台禁忌

- 避免各平台的负面词（见下方）
- 保留关键信息
- 验证时码精度匹配平台

---

## 各平台负面词清单

### Seedance 2.0
- 避免 "best quality", "8k", "highly detailed"（无意义质量词）
- 避免长时序（> 15s 单 prompt）
- 避免"future"、"revolutionary"（空话）

### 可灵 1.6
- 避免超 150 字
- 避免过细时码
- 避免西方人/场景（除非刻意）

### 即梦 3.0
- 避免超 80 字
- 避免堆砌运镜词
- 避免复杂灯光描述

### Sora
- 避免在 prompt 中指定声音（后期配音）
- 避免短碎时码
- 避免单 shot 短于 5s

### Veo 2/3
- 避免违反物理（漂浮、变大变小等不解释的超现实）
- 避免纯 2D 风格（Veo 倾向 3D）

### Runway Gen-3
- 避免在 prompt 中指定声音
- 避免过细的物理描述

---

## 转换示例

### 示例 1：Seedance → 可灵

**源 Seedance prompt**：
```
0-2s: Extreme close-up of mechanical watch, slow push-in at 0.2x speed, single hard key
light from upper-left 5500K, deep black background, no text, no other objects.

Sound: silence first 2s, then single soft mechanical tick every 1s. No music.

Aspect ratio: 1:1. Duration: 5 seconds.
```

**目标可灵 prompt**：
```
中文 prompt（< 150 字）：
极简特写机械腕表，置于抛光黑大理石面。
黑色背景，单一硬光从左上方 45° 照射，5500K。
慢速推进，速度 0.2x，5 秒。
表面反射可见，秒针走动微可见。
无文字，无其他物体。

风格：高端产品 hero shot，电影感。
```

**关键转换**：
- 英文 → 中文
- 删减时码（"0-2s" 简化为"5 秒"）
- 删减 SFX（可灵对声音弱化）
- 保留核心：watch / black background / hard key 5500K / slow push-in
- 增加风格关键词

### 示例 2：Seedance → Sora

**源 Seedance prompt**（15s, 3 镜头）：
```
0-5s: Black screen, dust particles, single warm light reveals mechanical watch on black
marble. Slow push-in. Watch fills frame.

5-10s: Watch face close-up. Second hand moves. Camera static. Catch light on bezel.

10-15s: Camera pulls back. Watch shrinks. Environment reveals — clean studio, soft
ambient. Brand mark fades in at end.

Sound: silence 2s, mechanical tick throughout, final piano chord on logo.
```

**目标 Sora prompt**（自然语言叙事）：
```
A cinematic 15-second product film for a luxury mechanical watch. The video opens in
total darkness, with only dust particles drifting through a single beam of light. After
two seconds of silence, a warm light source from upper-left slowly illuminates a polished
black marble surface where the watch rests. The camera begins a barely-perceptible push-in
toward the watch, with the watch occupying the lower center third of the frame.

As the camera closes in, the watch face fills the frame. The second hand begins to move
in real time. The bezel catches a single specular highlight. The camera holds static on
the face for a few moments, letting the viewer absorb the detail.

In the final five seconds, the camera slowly pulls back. The watch shrinks in frame as
the surrounding environment reveals — a clean, premium studio space with soft ambient
fill. As the camera arrives at the wide position, the brand mark fades in at center
frame, held for two seconds. The shot fades to black.

Color: cream highlight roll, deep warm shadow, metallic accent preservation. Gold indices
fully saturated, all other tones desaturated 75%.

No text overlays, no music, no human presence. Pure object reverence.
```

**关键转换**：
- 时码 → 自然语言（"after two seconds" / "in the final five seconds"）
- 删去 SFX 描述（Sora 后期配音）
- 增加文学性描写（Sora 适合自然语言）
- 保留所有视觉关键信息
- 加结尾 "fade to black" 描述

### 示例 3：Sora → Seedance（拆段）

**源 Sora prompt**（60s 长视频）：
```
A 60-second day-in-the-life of a founder. We start with a pre-dawn aerial of an empty
city. A single window is lit. Cut to the founder at her desk, screen glow on her face.
The day progresses — morning meetings, whiteboard sessions, customer calls. By dusk she
closes her laptop and walks out. The final shot is the empty desk in evening light.
```

**目标 Seedance prompts**（拆 6 段，每段 10s）：

```
PROMPT 1/6 (0-10s): PRE-DAWN CITY
Aerial wide shot, pre-dawn city, 5am. Empty streets, cool 7000K. Single lit window
visible. Camera slow forward drone movement. Sound: ambient city hum, distant bird.
Film grain 15%. No text.

PROMPT 2/6 (10-20s): FOUNDER AT DESK
Interior. Founder seated at desk, screen glow on face (cool 6500K monitor + warm 3000K
desk lamp). Pre-dawn window in background. Coffee steam in backlight. Camera slow push-in.
Shallow DOF. Sound: keyboard clicks, ambient room. No music.

PROMPT 3/6 (20-30s): MORNING WHITEBOARD
Hard cut. Whiteboard session. Founder (back to camera) pointing at diagrams. Two team
members watching. Cool morning 5500K. Camera slight handheld. Sound: conversation,
marker on whiteboard. Music enters: minimal piano, 80 BPM.

PROMPT 4/6 (30-40s): CUSTOMER CALL
Founder on phone, walking through office. Window light from camera-left 4800K. Handheld
documentary. Shallow DOF on her face. Sound: one-sided conversation fragments, ambient
office. Music continues.

PROMPT 5/6 (40-50s): AFTERNOON SUNSET
Founder at window, watching sunset. Golden hour 3200K. Camera slow dolly around her to
reveal city view. Music builds. Sound: ambient enriches, slight emotional peak.

PROMPT 6/6 (50-60s): CLOSING
Hard cut to: founder closes laptop, stands, walks out of frame. Camera holds on empty
desk in warm evening light. 2s hold. Fade to black. Music: single piano note, decay
to silence.
```

**关键转换**：
- 长叙事 → 6 段精确时码
- 视觉描述具体化（"whiteboard session" → "Founder (back to camera) pointing at diagrams"）
- 每个镜头给具体灯光、色温、相机运动
- 音乐时码精确到秒

---

## 平台选型决策树

```
你的视频需求是什么？
│
├── 30s+ 品牌片 / 故事片
│   ├── 后期配音 → Sora
│   └── 原生音 + 4K → Veo 3
│
├── 15s 单镜头产品 hero
│   ├── 物理真实（液体/玻璃/金属）→ Veo 2/3
│   ├── 强 motion control → Runway Gen-3
│   ├── 中文场景 + 1080p → 可灵 1.6
│   ├── 抖音生态 + 极简 → 即梦 3.0
│   └── 完整电影感 prompt → Seedance 2.0
│
├── 25-30s 电商信息流
│   ├── 抖音 → 即梦 3.0（最快）
│   ├── 完整 BGM + 字幕 → Seedance 2.0
│   └── 中文场景 → 可灵 1.6
│
├── 5-10s 短视频 hook
│   ├── 国产 → 可灵 1.6 / 即梦 3.0
│   ├── 物理真实 → Veo 2/3
│   └── 创意特效 → Pika / Runway
│
└── 多平台 A/B test
    └── 写一份主 prompt → 用本 skill 转换 3-4 个版本
```

---

## 平台速查表（一页打印）

| 平台 | 最佳用途 | 风格 | 字数 | 必带 |
|---|---|---|---|---|
| **Seedance 2.0** | 电影感、复杂 BGM、多资产 | 技术英文 | 100-250 词 | 时码、灯光、声音方向 |
| **可灵 1.6** | 国产场景、人像、1080p | 中文 + 运镜英文 | < 150 字 | 场景、动作、风格 |
| **即梦 3.0** | 抖音、极快、UGC 感 | 极短中文 | < 80 字 | 主语、动作、场景 |
| **Sora** | 长叙事、电影感、后期配音 | 自然语言 | 50-500 词 | 视觉细节、节奏 |
| **Veo 2/3** | 物理真实、4K、原生音 | 技术英文 | 100-300 词 | 物理细节、灯光 |
| **Runway Gen-3** | 强 motion、风格化 | 技术英文 | 100-200 词 | 相机、motion brush |
| **Pika** | 创意特效、风格化 | 简短 | < 100 词 | 风格关键词 |
| **Luma** | 自然相机运动 | 自然语言 | 50-200 词 | 相机运动、场景 |
| **MJ Video** | 与 MJ 图一致 | MJ 风格 | 与 MJ 图接近 | 风格 reference |

---

## 平台适配器硬规则

1. **转换后必须保留源 prompt 的核心创意意图**
2. **转换后必须删除源平台的特定语法**（如 Seedance 的 `@image1` → 可灵变成"基于参考图"）
3. **转换后必须遵守目标平台的字数与风格**
4. **A/B test 时同步转换至少 2 个平台**
5. **声音描述**：Seedance/可灵保留声音，Sora/Runway 删去声音
6. **时码精度**：Seedance 0.1s、可灵弱、即时无、Sora "at second X"
7. **运镜词**：Seedance 全支持、可灵中英混合、即时极简、Sora 自然语言
8. **灯光词**：Seedance 详细、可灵弱、即时弱、Sora 自然语言
9. **资产引用**：只有 Seedance 用 `@image1` / `@video1` / `@audio1` 语法
10. **转换后必读一遍**，确认能在目标平台直接使用

---

## 使用模板

### 模板 1：单平台转换

```
【源 prompt】
[粘贴源 prompt]

【源平台】
[Seedance 2.0 / Sora / etc.]

【目标平台】
[可灵 1.6 / 即梦 3.0 / Sora / Veo 2-3 / Runway Gen-3]

【转换后 prompt】
[输出目标平台格式的 prompt]

【转换说明】
- 删除了：[说明]
- 改写了：[说明]
- 保留了：[说明]
```

### 模板 2：多平台 A/B test

```
【源 prompt】
[粘贴源 prompt]

【Seedance 2.0 版本】
[...]

【可灵 1.6 版本】
[...]

【Sora 版本】
[...]

【即梦 3.0 版本】
[...]

【优先级建议】
- 主投：[建议]
- A/B：[建议]
```

---

## 与其他 skill 的关系

- 本 skill 不直接写 prompt，是**转换器**
- 上游：viral-hook / saas-launch / brand-tvc / ecommerce-feed / product-showcase / 任何品类 skill
- 下游：交付物（直接发到目标平台）
- 建议工作流：品类 skill 写主 prompt → 本 skill 转换为目标平台 → 投递

---

## 平台适配

本 skill 是元 skill，**无平台适配章节**。它本身就是平台适配器。
