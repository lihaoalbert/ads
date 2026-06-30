---
name: ad-brand-tvc
description: 生成品牌 TVC 与形象片视频 prompt。适用于品牌广告片、企业形象片、创始人 IP 短片、品牌周年庆、ESG 公益片、招聘片、高端发布会 opening。触发词：brand film、image piece、TVC、corporate video、anniversary、ESG、recruitment、founder story、brand story、品牌片、形象片、企业宣传片、TVC 广告片、周年庆、创始人故事。
---

# Brand TVC · 品牌 TVC 与形象片 Prompt

> 把品牌片做成"关于这个世界的诗"。让 Apple Keynote / 蒂芙尼广告 / 蔚来短片能用的 prompt 工程。

## 平台与输入规格

- **图像**：最多 9 张（产品、场景、人物、KV、品牌资产）
- **视频**：最多 3 段（参考片、品牌资产、调性参考）
- **音频**：最多 3 段（品牌音乐、声音设计、对白）
- **输出**：15s-180s，720p 同步音频
- **支持比例**：16:9（横屏主推）/ 9:16（竖屏社交版）/ 21:9（影院版）

---

## 5 种品牌片调性参考

| 品牌 | 核心调性 | 关键词 |
|---|---|---|
| **Apple** | 极简、产品即英雄、Hans Zimmer 风 | `minimal`, `product hero`, `Klein blue`, `innovation`, `single subject revelation` |
| **蒂芙尼** | Tiffany Blue、柔光、慢镜头、珠宝特写 | `Tiffany Blue #81D8D0`, `soft luxury`, `jewelry macro`, `golden hour` |
| **爱马仕** | 工艺、马术、皮革质感、橙色调 | `craft`, `saddle stitch`, `leather patina`, `orange H`, `workshop close-up` |
| **蔚来** | 自然光、汽车剖面、慢镜头、城市/自然交替 | `electric car`, `arctic landscape`, `lifestyle aspirational`, `blue hour` |
| **农夫山泉** | 自然、纯净、长白山、纪录片感 | `Changbai Mountain`, `documentary`, `water source`, `natural light` |
| **老乡鸡** | 真实、办公室、老板出镜、土到极致就是潮 | `corporate real`, `CEO transparency`, `farm-to-table` |
| **蕉下** | 防晒、清新、夏日、轻盈、ins 风 | `summer light`, `jelly color`, `lightweight` |
| **始祖鸟** | 户外、极限、山脉、力量 | `alpine`, `rock climbing`, `technical gear`, `epic landscape` |

更多品牌调性见 `_shared/brand-tropes.md`。

---

## 3 幕剧结构（所有品牌片基础）

```
第 1 幕 · 建立（0-25%）  → 世界/语境/状态，受众被引入
第 2 幕 · 冲突（25-75%） → 紧张/挑战/承诺/品牌动作
第 3 幕 · 升华（75-100%）→ 解决/情感回报/品牌符号
```

**关键原则**：
- **不要在 hook 放 logo**。Logo 是回报，不是钩子
- **第一幕建立情绪**（不是事实）
- **第二幕展示行动**（不是讲功能）
- **第三幕留出留白**（不是堆 CTA）

---

## 4 种结构模板

### 1. The Single Subject · 单一主体

**适用**：产品发布、周年庆、品牌核心资产
**时长**：15-30s
**结构**：单一主体从环境中被揭示、激活、升华

```
0-3s: 黑屏或环境建立（无主体）
3-10s: 主体从黑/虚空中揭示（slow reveal）
10-18s: 主体在空间中"活起来"（光影变化、动态、细节）
18-25s: 主体 + 品牌符号同框（无文字）
25-30s: 收尾留白
```

### 2. The Day Arc · 一日弧线

**适用**：生活方式、创始人故事、24 小时
**时长**：60-180s
**结构**：跟拍一日重要时刻

```
0-10s: Pre-dawn / 5am（空城/家/工作室，开始的安静）
10-30s: 早晨（工作开始、第一动作）
30-60s: 上午（核心动作、挑战、对话）
60-90s: 中午/下午（高潮、转折、决定）
90-120s: 傍晚（结果、回报、收尾）
120-150s: 夜（工作完成、城市安静、回到开始）
150-180s: 收尾（人物 + 环境/产品/品牌符号）
```

### 3. The Ensemble · 群像

**适用**：ESG、招聘片、品牌生态
**时长**：60-120s
**结构**：多个并置的故事切片 → 汇合到品牌承诺

```
0-10s: 第一个人物（独立故事开始）
10-30s: 第二、三个人物（平行剪辑）
30-60s: 多人物互动或环境汇合
60-90s: 共同行动/共同目标
90-120s: 收尾（群像 + 品牌符号）
```

### 4. The Concept Macro · 概念微距

**适用**：科技、AI、抽象品牌价值
**时长**：30-60s
**结构**：微距揭示核心概念 → 拉远到全貌

```
0-5s: 微距开场（细节、纹理、抽象）
5-15s: 微距中主体显现
15-30s: 拉远揭示全环境/全系统
30-45s: 概念在实际场景中体现
45-60s: 收尾（品牌符号）
```

---

## 6 种镜头语言（品牌片专属）

### The Slow Push-In · 慢推进
**品牌片的主力镜头**。Camera 6 秒内推进 4 英尺。Constant speed，无加速。Subject 保持相同 framing ratio 因为 camera 补偿。Slight DOF shift 随距离变化。Background compresses。

```
Camera dolly forward 4 feet over 6 seconds. Constant speed, no acceleration. Subject keeps
the same framing ratio because the camera compensates. Slight depth-of-field shift with
distance. Background compresses. Effect is subliminal — viewer doesn't consciously notice
but feels the growing intimacy.
```

### The Held Wide · 锁 wide
**最克制的镜头**。Camera 完全锁死。Wide 画面内所有动作发生在画面内。最适合纪录片感品牌片或留白美学。

```
Camera locked wide on [subject/environment]. No movement for [duration]. All action occurs
within the static frame. The stillness amplifies whatever happens inside the frame.
```

### The Reveal Push · 揭示推进
**最戏剧的镜头**。从 tight 主体开始 → 拉远揭示全环境 → 主体成为大场景的一部分。

```
Camera begins tight on [subject detail]. Begins slow pull-back. Subject shrinks in frame
as environment reveals around it. The reveal happens organically — viewer discovers the
context as the camera moves. Total pull-back: 8-12 seconds.
```

### The Slide and Reveal · 滑动揭示
**无脸/产品专属**。Camera 水平滑过表面，元素逐一 reveal。

```
Camera slides horizontally across [surface/space]. New elements reveal one at a time as the
camera passes. Continuous smooth motion. No cuts. The audience reads the composition
through the camera's movement.
```

### The Tilt Up · 仰起
**建筑/规模感**。从地面细节仰起到顶/天空。

```
Camera starts at [ground level detail]. Begins slow tilt up. Reveals the full [building/figure/
landscape] in vertical. Tilt speed: 0.5° per second. Effect: building scale becomes monumental.
```

### The Lingering Frame · 留 frame
**情绪收尾**。Camera 到达 subject 后 hold 2s 再继续运动。

```
Camera arrives at [subject]. Holds for 2 full seconds with no motion. Then continues [next
movement]. The hold creates space for the viewer to absorb the moment.
```

---

## 5 种灯光语言

### Available Light · 可用光
只用自然光。golden hour、blue hour、overcast、noon。**这是 Apple/特斯拉/Patagonia 的选择**。
色温：随时间变化（golden 3200K、overcast 6500K）。

### Single Hard Key · 单硬 key
**戏剧感品牌片**。单一硬光源从一侧。深 shadow 占 40-60% 画面。色温 3200K。**这是 Aēsop / Diptyque / 蒂芙尼广告的选择**。

### Wrap Soft · 包裹柔光
**产品/beauty 品牌**。Large softbox 从 camera 一侧包裹光。Continuous 高光-阴影梯度，无硬边。色温 4800-5500K。**这是 SK-II / 海蓝之谜 / 苹果产品片的选择**。

### High-Key Clean · 高调干净
**消费品/家庭**。多 soft source 全面消除 shadow。Color neutral 5500K。**这是无印良品/戴森 的选择**。

### Practical Motivated · 场景驱动
**真实场景**。光源来自画面内的灯、窗、屏幕、霓虹。**这是 Airbnb/蔚来 的选择**。

---

## 留白美学（品牌片核心）

> 留白不是"没东西"。是"主动选择不让什么东西进画面"。

**留白规则**：
1. **单一主体时**：留 40-60% 画面给背景/负空间
2. **群像时**：每个人物周围都有"呼吸空间"
3. **产品时**：产品在画面中央，但周围环境也是构图
4. **音乐时**：每 15 秒至少 1 秒纯乐器/纯静音
5. **结尾时**：最后一秒必为黑屏或纯 logo hold（**不是 CTA**）

---

## 声音设计（品牌片）

### 音乐类型
| 调性 | 风格 | 参考 |
|---|---|---|
| 极简科技 | 现代极简、合成、节拍精准 | Apple、Hans Zimmer |
| 温暖真实 | 原声乐器、轻钢琴、acoustic | 农夫山泉、Patagonia |
| 史诗 | 弦乐 + 极弱打击乐 + 上升感 | 蔚来、特斯拉 |
| 亲密 | 极小编制、单一乐器 | 蒂芙尼、Aēsop |
| 节奏 | 电子节拍 + drop 节奏 | 蕉下、lululemon |

### 静音/留白
- 永远在 hook 第一秒保留 0.3-0.5s 静音
- 每个 beat drop 之前留 0.5-1s 静音
- 结尾必留 1-2s 留白在 logo 出现前

### 文字 overlay（品牌片避免）
- 品牌片**不**用文字 overlay（除结尾 logo）
- 文字 overlay 留给信息流广告和电商广告
- 如果一定要用：极简、单一词、kinetic typography

---

## 完整示例 Prompt

### 示例 1：高端电饭煲品牌片（30s, 16:9）

```
SEEDANCE 2.0 PROMPT — BRAND FILM, 30 SECONDS, 16:9

PRE-DAWN (0-5s):
Wide shot, kitchen at 5am. Empty, clean, stone counter. Cool 6500K ambient from window.
Single rice cooker (matte black ceramic) sits center frame on counter, unlit. Camera static.
Sound: silence, then distant morning birds. Subtle bass drone begins at 0.3s, near subliminal.
Film grain 15%.

HERO REVEAL (5-12s):
Camera begins extremely slow push-in toward rice cooker. Speed: 0.2x normal. At 8s, single
warm light from inside cooker turns on (1900K amber glow), backlighting subject from below.
Steam begins rising slow motion from cooker vent. Color grade shifts: cool background, warm
subject. Camera continues push-in. Sound: music enters — single piano note, minor key,
sustained.

PRODUCT IN LIFE (12-22s):
Hard cut to: hands in frame (no face) preparing rice — washing, measuring, pouring. Shallow
DOF. Warm morning light from window camera-left (3800K). Cut to: rice cooker button pressed.
Camera static. Steam billows out. Cut to: family breakfast, hands passing bowls (no faces, just
hands and table). Warm, lived-in, real. Color grade: golden hour warmth throughout. Sound:
music builds — strings enter under piano, slow emotional swell. Ambient: gentle kitchen
sounds (water, chopsticks).

RESOLUTION (22-28s):
Wide pull-back. Final shot: rice cooker on counter, now beside a steaming bowl of rice and
fresh ingredients. Morning light stronger. Camera slow pull-back reveals the full kitchen —
a lived-in family kitchen. Music reaches emotional peak then begins to resolve.

CLOSING (28-30s):
Hard cut to black. Hold 1.5s silence. Then: brand mark fades in, center frame, white on black,
held 1.5s. No text, no tagline. Music: single piano chord sustained, decay to silence.

Aspect ratio: 16:9. Duration: 30s. Mood: warm, family, real, premium. NOT aspirational, NOT
glossy — earned warmth.
```

### 示例 2：科技公司形象片（60s, 16:9）

```
SEEDANCE 2.0 PROMPT — CORPORATE BRAND FILM, 60 SECONDS, 16:9

ESTABLISH (0-8s):
Aerial wide shot: city at dawn. Empty streets. Cool 6500K. Drone slow forward movement.
Single lit window visible in distance. Sound: low ambient city hum. Single sustained synth
pad. Film grain.

INTRO (8-18s):
Cut to interior: small team in early-morning office. Three figures at desks, no faces in
focus. Real work — typing, sketching, on phone. Window light mixed with desk lamp warmth
(3000K practical). Documentary feel — slight handheld. Camera slow push-in. Sound: music
builds — piano joins, then light percussion. Ambient: real office sounds (keyboard, paper).

THE WORK (18-35s):
Montage of work moments (each 2-3s, 6-8 shots):
- Hands sketching on whiteboard
- Server room: rows of blinking lights, slow push-in
- Engineer focused on monitor, side profile
- Empty meeting room with single laptop open
- Customer service rep on phone, warm smile
- Late-night office, single figure still working
Camera varies: static, slight push, slight handheld. Color grade consistent. Sound: music
builds continuously. Quick natural SFX in each shot.

THE PROMISE (35-50s):
Pull back to wide: the entire office floor at dusk. 50+ people working, warm 3200K overhead.
Camera slow crane up revealing the full space. Music reaches emotional peak — strings enter,
full arrangement. Sound: ambient enriches — phones, voices, machines.

THE BRAND (50-58s):
Cut to: single shot of empty corner office, late afternoon light. Desk with a notebook, pen,
chair pushed back. Camera slow push-in to desk. Music begins to resolve.

CLOSE (58-60s):
Hard cut to: product logo in soft white light, centered on black background. Hold 2s. No
text. Music: single final piano note, decay to silence.

Aspect ratio: 16:9. Duration: 60s. Mood: real, earned, focused, human-scale.
```

### 示例 3：ESG 公益片（90s, 16:9）

```
SEEDANCE 2.0 PROMPT — ESG BRAND FILM, 90 SECONDS, 16:9

ESTABLISH CONTEXT (0-15s):
Aerial: deforested hillside (real, not dramatized). Camera slow pan across empty land. Cool
overcast 6000K. Sound: wind, distant birds. Music: single low cello, sustained minor key.
At 10s, cut to close-up of seedling being planted in hand, soil crumbling. Camera handheld,
documentary. No music change, just ambient continues.

THE WORK (15-45s):
Montage (each 3-4s):
- Volunteers planting trees, hands in soil, wide showing the hillside with new green
- Researchers in field, taking measurements, sun behind them, golden hour
- Local community member, hands holding seedling, shallow DOF
- Drone pulling back to show restored forest area
- Children's hands planting, bright future symbol
Camera: mostly handheld documentary, with strategic drone shots for scale. Color: real
natural light, no stylization. Music: slowly building, second cello enters, then viola.

THE COMMITMENT (45-70s):
Aerial: full restored forest, green covering hillside. Camera slow orbit. Golden hour 3200K
warm light. Music: full ensemble, emotional peak. Sound: birds, wind through leaves.

THE PROMISE (70-85s):
Cut to: brand founder in restored forest, standing among trees. Three-quarter shot, golden
hour backlight. Direct to camera. Subtle smile. Hands in pockets. Camera static. Music
softens. Ambient: forest sounds.

CLOSE (85-90s):
Hard cut to black. Hold 2s. Brand mark fades in. Tagline fades in below: small, white, sans
serif. Music: resolves. Decay to silence.

Aspect ratio: 16:9. Duration: 90s. Mood: real commitment, not marketing.
```

---

## 品牌片硬规则

1. **logo 永远在最后 5% 出现**（不是 hook）
2. **不开场在产品上**（开在环境/语境/状态）
3. **单主体时 40-60% 留白**
4. **每 15 秒至少 1 秒纯乐器/纯静音**
5. **结尾必留 1-2 秒留白在 logo 前**
6. **不写文字 overlay**（除结尾 logo + tagline）
7. **不用 upbeat corporate music**（过时）
8. **不堆砌 logo 出现次数**（出现 1 次足够）

---

## 平台适配

### Seedance 2.0
- 完整 30-180s 单 prompt
- 详细灯光 + 镜头运动 + 声音时码
- 4-15s 但可拼接 60-180s
- 用 `@image1` `@video1` 引用品牌资产

### 可灵 1.6
- 中文 prompt
- 5-10s 单段
- 适合"单一主体 hero reveal"模式
- 强调"高级感"、"电影感"

### 即梦 3.0
- 极短 prompt
- 5-15s
- 适合产品 hero shot 衍生

### Sora
- **首选**。Sora 擅长 60s+ 电影感叙事
- 5-60s+ 适合完整品牌故事
- 自然语言描述分镜
- 后期配音

### Veo 2/3
- 物理准确（自然光、自然材质）
- 5-8s 但 4K
- 适合自然光品牌片
- 原生音支持

### Runway Gen-3
- 强 motion control
- 4-10s
- 适合短品牌片（15-30s）
- 不支持原生音