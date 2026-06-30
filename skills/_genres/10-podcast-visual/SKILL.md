---
name: ad-podcast-visual
description: 生成播客片段可视化视频 prompt。适用于播客切片视频、音视频化内容、audiogram 替代、播客高光集锦、采访切片视觉。触发词：podcast、audio clip、audiogram、interview clip、sound bite、audio visual、podcast video、episode highlight、podcast clip、播客、切片、高光。
---

# Podcast Visual · 音频到视频转换 Prompt

> 用 Seedance 2.0 把播客音频转换为电影感视觉内容。完全用构造的影像建立叙事驱动的视觉体验，替代静态 audiogram。

---

## 平台与输入规格

**主要输入**：
- 最多 3 个音频文件（播客片段、采访节选、sound bite、episode 高光）
- 音频的转录或关键引语文本
- Speaker 名字 + 简要 context（话题、节目名、调性）
- 期望视觉风格（abstract、cinematic、interview reconstruction、kinetic）
- 目标平台（IG Reels、YouTube Shorts、LinkedIn、TikTok）
- 比例：9:16（竖屏/移动优先）/ 16:9（宽屏）/ 1:1（方形）

**音频文件处理**：
- 文件 1：主片段 — 被可视化的主 sound bite 或关键引语
- 文件 2（可选）：intro 或 context 片段 — hook 前建立叙事
- 文件 3（可选）：反应或跟进片段 — speaker 反应、co-host 时刻、观众反应
- 时长指导：每片段 15–90 秒；总序列最长 3 分钟

**写 prompt 前从音频提取**：
- 单一最可引用的句子（变视觉锚）
- 情感 register：contemplative、fired-up、vulnerable、instructive、funny
- 节奏：fast punchy vs slow deliberate delivery
- 自然停顿：沉默住哪里（变视觉呼吸时刻）
- Speaker 能量级：seated calm、animated gesturing、emotional peak

---

## 核心哲学

| 旧模型（audiogram） | 新模型（podcast visual） |
|---|---|
| 显示波形 | 显示词感觉像什么 |
| 静态背景图 | 构造的电影环境 |
| Speaker 照片作 thumbnail | Speaker 在场景中重建 |
| 通用品牌色 | 灯光与氛围匹配调性 |
| 被动观看 | 主动情感参与 |
| 针对"audio on"优化 | 即使静音也引人 |
| 优化"音频开" | 即使静音也引人 |

---

## 4 种 2 秒 Hook 模式

### The Quote Impact · 引语冲击

把片段中最挑衅的句子在音频开始前显示为大 kinetic 文本。文本以重量到达 — 不是温柔淡入而是硬切或 push-in。背景模糊或暗，强制文本全焦。

**何时用**：有单一毁灭性句子的片段、contrarian take、反直觉统计、对常规智慧的直接挑战。

**Prompt 执行**：`bold white sans-serif typography slams onto dark background, camera holds for 1.5 seconds, then cuts to speaker close-up, shallow depth of field, background softly bokeh'd`

### The Reaction Shot · 反应镜头

在峰值情感表达时刻 — 惊讶、笑、conviction、vulnerability — 在任何 context 前就开场到 speaker 脸。创造好奇缺口：viewer 需要听什么导致那个表情。

**何时用**：采访发生真实反应的瞬间、speaker 重温 visceral 东西的 storytelling 片段、realization 或 revelation 时刻。

**Prompt 执行**：`extreme close-up on speaker's face, caught mid-expression, eyes slightly wide, ambient room sound implied by environment, camera slowly eases back over 3 seconds to reveal setting`

### The Visual Metaphor · 视觉隐喻

根本不展示 speaker，开场是环境或抽象图像代表片段的核心概念。burnout 的播客开场 dying embers。compounding returns 片段开场 single drop rippling outward。metaphor 做 expository 工作让音频专注深度。

**何时用**：概念重的片段、哲学讨论、任何想法比传递它的人更强大的片段。

**Prompt 执行**：明确指定 metaphor 对象、其灯光、其运动质量与精确相机行为（慢推、轨道、静态 hold 前景元素飘过）

### The Sound Wave Art · 声波艺术

不是功能 audiogram 波形 — 而是声音作为视觉雕塑的艺术渲染。粒子按想象语音 cadence 形成与消散。光弯过空气如被声音振动。声音变美，非信息性。

**何时用**：音乐相邻播客、高制作品牌内容、想 foreground 媒介本身 craft 的时刻。

**Prompt 执行**：指定粒子行为、调色板系到片段情感 register、运动是 rhythmic/predictable 还是 fluid/organic。避免"waveform" — 描述为"acoustic particle field"或"resonant light diffusion"

---

## 4 种视觉格式

### Abstract Visualization · 抽象可视化

音频启发一个完全不含 speaker 的视觉世界。抽象影像 — 光、纹理、粒子系统、颜色梯度、流体动力学 — 响应想象音频的情感弧进化。

**核心参数**：
- 色温必须匹配情感调性（cool/blue 给分析、warm/amber 给亲密、high-contrast 给对抗）
- 运动应随语音节奏呼吸 — 停顿时慢、强调时加速
- 避免字面表现；视觉是解释性，非图解
- 9:16 移动最佳，full-bleed 构图

**Prompt 元素**：主导调色板、运动行为（fluid、particle、crystalline、liquid、smoke）、相机行为（static、slow push、orbital）、环境是 finite（光边暗示的房间）还是 infinite（虚空）

### Cinematic B-Roll Narrative · 电影 b-roll 叙事

构造一系列视觉，传统纪录会作为 b-roll 伴音频。除了这里每帧都生成 — 无 stock footage、无妥协。b-roll 讲述词的故事。

**核心参数**：
- 每个视觉 beat 对应片段中一个句子或短语
- 环境具体：不是"a city"而是"a rain-slicked street at 11 PM, single sodium-vapor streetlight, no pedestrians"
- 物体带象征重量：speaker 谈 scarcity 显示 empty shelves；谈 abundance 显示 overflowing market
- 相机运动被驱动 — 紧张 build 时 zoom-in、perspective 扩大时切到 wide

**Prompt 元素**：具体环境（time of day、weather、暗示的地理）、1-2 关键物体在画面、相机运动、灯光源、调色方向（film noir、golden hour、overcast flat light、neon-saturated）

### Split-Screen Interview Reconstruction · 分屏采访重建

把播客对话重建为像拍摄的采访，两个构造环境分屏。每个 speaker 占不同视觉空间 — 通过灯光色温、景深、环境细节区分 — 同时保持视觉对话。

**核心参数**：
- 左与右面板设计上视觉不对称，不只镜像
- 每个 speaker 灯光传达其角色：warmer 给 guest/storyteller、cooler-neutral 给 host/interrogator
- 面板间相机行为应不同：一个 speaker 慢 push-in，另一个 static hold
- 不可见编辑：两个面板感觉属于同一时刻即使构图分离

**Prompt 元素**：面板比（50/50、60/40、或动态 shift）、每个环境描述、每个灯光方案、每个相机行为、面板间是否有视觉 bleed 或硬线

### Kinetic Typography · 动态字体

字本身成为视觉。转录动起来 — 字母形成、词缩放、短语碰撞、关键术语扩展填满画面。背景从属于类型。

**核心参数**：
- 字体重量必须重 — 播客视觉无 light 或 thin 重量；冲击需要质量
- 运动编排跟随语音节奏，不只意思
- 颜色对比必须 survive 浅与深模式观看
- 关键词得到视觉区分：scale、color pop、brief hold、shake-on-impact
- 次要文本（speaker name、show name、timestamp）不应与主引语文本竞争

**Prompt 元素**：主字体风格（condensed sans、geometric sans、slab serif、display）、每词类型动画行为（动词得 thrust/motion、名词得 scale、标点得 pause）、背景处理（solid、gradient、subtle texture、barely-there environmental photo）、行间转场行为

---

## 音视频同步技巧

Seedance 2.0 从文本生成视频，不直接从音频输入。同步视觉节奏到音频内容是在 prompting 阶段解决的 craft 挑战。

### 节拍匹配视觉到语音节奏

写 prompt 前映射片段的 cadence。快谈 speaker 信息密度高需要更短 hold 时间与更多 cut 暗示的视觉。慢、有意 speaker — 那种为效果暂停 — 需要能随之呼吸的视觉。

**实用方法**：
- 计数每秒音节数（粗略：slow = 低于 3/sec、normal = 3-5/sec、fast = 5+/sec）
- 慢 speaker：指定长相机 hold、环境漂移、单一持续构图
- 快 speaker：指定暗示的 cut 节奏、画面中多视觉平面、创造自然 layering 的前景元素

### 强调时刻

识别片段中承载最多重量的 2-3 个词或短语。这些变视觉事件 — push-in、光 shift、粒子爆裂、文本 scale 事件。Prompt 应精确描述。

**Prompt 语言示例**：
- `At the word 'everything,' camera completes its slow push-in to extreme close-up`
- `The phrase 'no one told me' appears in oversized type, centered, holds for 1.5 seconds before dissolving`
- `Warm backlight intensifies for 0.8 seconds aligned with the speaker's raised hand gesture`

### 停顿可视化

播客片段中的沉默是有意的。伟大 speaker 用停顿如标点。这些时刻是视觉机会：held frame、慢动作呼气、构图中的空白呼吸。**不在停顿时切走** — hold，让紧张活下去。

**停顿 Prompt 语言**：`camera holds completely static` / `particle motion slows to near-still` / `background light dims 15% and recovers` / `single dust mote drifts through foreground`

---

## 非直播内容的镜头与构图

Seedance 2.0 播客视觉中一切是构造的，不是捕获的。这不是限制 — 正是整个点。相机行为必须刻意指定。

**播客视觉核心镜头词汇**：

- **Slow push-in（dolly in）**：随时间建立亲密与紧迫；用于 build speaker 词的 conviction
- **Static hold**：signal 稳定性与权威；speaker 词足够确定相机不必动
- **Slow rack focus**：从背景到前景（或反）转 attention；用于叙事 pivots
- **Orbital（360 slow arc）**：在主体或物体周围创造维度感；用于抽象或隐喻序列
- **Floating handheld**：模拟在场与纪录亲密；指定"subtle organic camera drift, not mechanical"以区分 tripod hold
- **Extreme close-up（ECU）**：细节 shot — 眼、手、嘴、物 — 不需全画面 context 就 signal 情绪强度

**构图原则**：
- 竖屏（9:16）：把主体放 upper third 眼高；下三分之一留空间给字体 overlay
- 宽屏（16:9）：严格三分法；避免采访重建的中心框静态构图
- 方形（1:1）：当海报处理 — 每帧应自包含且图形大胆
- 总是指定负空间意图：`empty space to the right of the speaker implies room for text overlay`

---

## 灯光

灯光是构造播客视觉中单一最强情感信号。精确指定。

### Studio Interview Recreation · 演播室采访重建

干净、专业环境，读作受控非无菌。两点或三点布光。主体清晰照明；背景分离但不过曝。

**Prompt 语言**：`soft key light from camera-left, warm 4800K, catchlight visible in eyes; subtle fill from camera-right at 1/3 power; dark grey background with faint rim separation from practical studio light; no hard shadows on face`

### Abstract Void · 抽象虚空

主体或物体存在于纯黑暗中，被单一驱动源照明。极对比。背景什么都不给 — 所有注意力在主体。这风格适合词是唯一重要的任何片段。

**Prompt 语言**：`single motivated light source from above-left, 3200K tungsten warmth, subject is lit in isolation against black void, no ambient fill, deep shadow on right side of face, high contrast ratio`

### Warm Conversation · 温暖对话

亲密、邀请、lived-in。暗示真实对话发生在真实空间 — 厨房、客厅、咖啡馆 booth。光源是 practical：窗、灯、蜡烛。色温暖（2700K–3200K）。**这是信任的灯光**。

**Prompt 语言**：`warm practical lamp at frame-right, 2700K, soft pool of light; secondary fill from large window implied off-frame left, cool daylight, low intensity; environment reads as domestic interior, bookshelves soft in background, overall low-contrast warmth`

### Dramatic Single Source · 戏剧单源

一个硬光。其他一切是黑或很深 shadow。**这是揭示、stakes、被迫开放诚实的灯光**。用于 speaker 说他们通常不会公开说的事的片段。

**Prompt 语言**：`single hard light source from above, 5500K, 45-degree angle to subject, no fill, deep shadows across lower face and neck, light falls off sharply, background completely unlit, high-drama chiaroscuro treatment`

---

## 字体

当文本出现在视频中 — 引语、speaker ID、timestamp — 必须与视觉同等小心地设计。

### 引语显示技巧

**Full-frame 字体 hold**：引语作为主视觉出现。大、粗、白或奶油文本在暗背景。文本本身就是画面。用于最强大单句。

**Lower-third 持续文本**：引语在 speaker 视觉期间作为 lower-third 跑。不是字幕 — 引语被选为 impact、非转录准确性。用重于正文字体的重量。最多 10-12 词。

**Word-by-word reveal**：每个词单独出现，timed 到 delivery 节奏。Prompt 必须指定动画行为：`words appear with a hard cut at each syllable boundary, no fades, duration of each word matches speech pacing`

**Floating quote with depth**：文本看起来存在于场景内三维空间，像词物理在场。Prompt：`quote text appears to float in mid-air within the environment, slight parallax offset from background movement, letters cast soft shadow onto the space behind them`

### Speaker 识别

Speaker 名字与节目/平台名出现在前 5 秒内并在结尾再出现。除非品牌建设是主要目标，否则从属于引语。

**位置选项**：
- 左下角，较小类型，对比背景
- 右上配节目 logo 处理
- 只结尾帧 — 全屏 speaker 名字、episode title、call-to-action

**字体规则**：speaker ID 字体应与引语文本同族，更低重量（regular vs bold）。**永不两个竞争 display 字体**。

### 持续字幕

用于 TikTok/Reels 播客切片，burned-in 字幕是预期的：
- 位置：中间底部，平台 UI 上方（底边 20%）
- 风格：粗 sans-serif、白色配黑轮廓或暗背景条
- 计时：逐字或逐短语同步音频
- Prompt 措辞：`Burned-in subtitle text appears word-by-word synced to speech rhythm. Bold white sans-serif, center-bottom positioning above platform UI. Dark semi-transparent bar behind text for legibility`

### 时间戳标记

对于带多音频文件的较长片段，时间戳标记把 viewer 定向到 episode 内。这些 subtle — 右上小徽章、episode 时间小 sans-serif。它们加可信度（这是值得找的真实 episode）不与主视觉竞争。

---

## 完整示例 Prompt

### 示例 1：Conviction Statement（抽象虚空, 9:16, 45s）

**Context**：创始人描述她决定 quit 公司职位的瞬间。单一音频片段 45 秒。引语："I wasn't jumping. I was finally standing still."

```
Seedance 2.0 video prompt, 9:16 vertical, 45 seconds:

Opening frame: pure black void, single tungsten-warm spotlight descends from directly above,
illuminating only the empty center of frame. Dust particles drift slowly through the beam.
Camera is completely static. Hold 2 seconds.

At second 2: bold white condensed sans-serif text appears with a hard cut — "I wasn't jumping."
— centered at mid-frame, massive scale, filling 60% of horizontal width. Text holds for 1.8
seconds with absolute stillness. No animation, no fade. The words have weight.

Hard cut to black. 0.5 second black.

Text reappears: "I was finally standing still." — same font, same scale, same position. Camera
begins an imperceptibly slow push-in toward the text, barely perceptible over 3 seconds. Text
dissolves.

At second 8: transition to extreme close-up on a woman's hands resting palms-down on a dark wooden
desk, ring light catchlight visible on skin, warm 3200K key light from camera-left. Hands are
still, completely still. Camera holds.

Slow pull-back over 12 seconds reveals the desk, a single sheet of paper face-down on the surface,
pen beside it. The environment implies a home office — dark bookshelf edge visible, one small
practical lamp providing ambient fill. The scene is intimate and decisive.

At second 28: the hands turn the paper over. Slow motion, 50% speed. We do not see what is
written. Camera slowly rises from hands to the window behind the desk, soft late-afternoon light,
city skyline slightly out of focus.

Final 8 seconds: frame holds on the window with golden-hour light. Speaker name appears lower-left
in clean white regular-weight sans-serif: "— [Speaker Name]." below it in smaller type:
"@showname | Episode 47." Fade to black.

Color grade: high contrast, warm shadows, teal-pulled highlights. Cinematic aspect, no vignette.
```

### 示例 2：专家 Take（分屏采访重建, 16:9, 75s）

**Context**：双人播客。host 与 guest 讨论为什么大多数 startup pivots 失败。两个音频片段 — host 问 + guest 答。组合 75 秒。

```
Seedance 2.0 video prompt, 16:9 widescreen, 75 seconds:

Opening: split-screen, hard vertical line at 50% horizontal. Left panel: host environment — modern
home office, cool-toned ambient light, bookshelves visible in background out of focus, camera at
eye level, static hold, subject framing leaves slight negative space on their right for visual
breathing room. Right panel: guest environment — warmer, slightly softer ambience, practical desk
lamp at frame-right, 2800K warmth, camera position slightly lower than eye-level suggesting the
guest is more relaxed.

Both panels are simultaneously visible. The subjects are constructed, not real footage.

Left panel subject: man, early 40s, lean posture, dark shirt, slightly leaning forward toward
camera, expression attentive, one hand resting on desk, neutral background with soft depth
separation. Light: key light from camera-left 4500K, minimal fill, clean catchlight.

Right panel subject: woman, mid-30s, natural posture, light-colored top, relaxed but engaged
expression, hands occasionally gesture just below frame. Light: warm key from camera-right 3000K,
softer shadow wrap, environment feels more inhabited.

At second 8: left panel pushes to 60% of screen width as host speaks. Right panel reduces to 40%,
subject slightly defocused. No title card yet.

At second 22: guest begins speaking. Panels return to 50/50. Left panel camera begins barely
perceptible slow zoom-in on host's listening expression. Right panel camera holds static on guest.

At second 35: key quote from guest appears as lower-third overlay on the right panel, white bold
condensed sans-serif on semi-transparent dark strip: "Most pivots fail because the founders pivot
away from pain instead of toward insight." Text persists for 6 seconds, then dissolves.

Final 15 seconds: both panels hold in conversation mode, cameras hold static. Full-screen end
frame fades in from black: episode title centered in clean display type, both names and handles
below in smaller weight, podcast logo upper-right corner. Dark background, minimal, professional.

Color grade: both panels intentionally slightly different — left cooler, right warmer — reinforcing
their distinct perspectives. No filter effect, cinematic naturalism.
```

### 示例 3：Vulnerable Moment（电影 b-roll 叙事, 9:16, 60s）

**Context**：Solo 播客 host 反思 burnout。单一音频片段 60 秒。情绪、内省 delivery。关键句："I kept shipping things I didn't believe in anymore."

```
Seedance 2.0 video prompt, 9:16 vertical, 60 seconds:

Opening 3 seconds: extreme close-up on a laptop keyboard, single finger resting on the Enter key,
not pressing. Shallow depth of field, bokeh'd background implies a dim room. Camera holds static.
The finger does not move. No other motion in frame.

Cut at second 3: interior of a home office at night. Blue-grey ambient light from a monitor out of
frame to the left. Desk covered in post-it notes, cups, cables — organized chaos of overwork.
Camera positioned low, looking up at the desk from below-counter angle. Slow dolly-left movement,
5-second duration, revealing more of the desk's surface and a wall of notes behind. One note reads
"SHIP IT" in visible handwriting but slightly out of focus.

Cut at second 14: back to the keyboard close-up, now slightly wider — we see both hands, neither
moving. Camera begins an extremely slow push-in toward the hands over 8 seconds.

Cut at second 22: new environment. A coffee cup, half-full, cold. Steam: none. Morning light implied
from window light on the cup's surface — but the light is pale, low-energy overcast. Camera static.
Cup is centered in frame. 4 second hold.

Cut at second 26: corridor of a generic office building, late at night, fluorescent lights, empty.
Camera at end of corridor looking down its length. Camera does not move for 5 seconds, then begins
an extremely slow push forward down the corridor.

At second 31: kinetic text overlaid on the corridor shot: words appear one at a time, white heavy-
weight sans-serif, centered: "things" — "I" — "didn't" — "believe" — "in" — "anymore." Each word
appears at the rhythm of the imagined speech delivery (slow, deliberate). Final word "anymore."
holds for 2 seconds, then the entire corridor shot and text fades to a held black.

From second 45: return to laptop close-up, tightest framing yet — just the trackpad, one thumb
resting on it. Stillness. Over 8 seconds, a single small light — implied notification — pulses
twice on the screen reflection in the trackpad surface. The thumb does not move.

Final 7 seconds: fade to deep navy. Speaker handle appears in small white regular-weight type,
center-frame. Below it: episode name. Below that: "full episode linked in bio." All text fades in
slowly, no animation.

Color grade: desaturated, cool blue-green shadows, low contrast in highlights. The visual
language of exhaustion. No warmth until there is something to be warm about — and in this clip,
there isn't.
```

---

## 10 条 Prompt 规则

| # | 规则 |
|---|---|
| 1 | **每个视觉元素必须服务音频的情感内容 — 无情感目的的装饰 shot** |
| 2 | **永远不在 prompt 用"waveform"**。波形是音频数据的技术表现。Seedance 2.0 播客视觉是意义的电影翻译。用"acoustic particle field"、"resonant light behavior"、"sound-reactive atmospheric texture" — 或更好，描述情绪看起来像什么而非声音看起来像什么 |
| 3 | **用秒指定计时**。Seedance 2.0 prompts 包含"at second X"指导产生比仅描述静态状态更连贯的视觉序列。把每个视觉事件 map 到时间锚 |
| 4 | **每场景一个主视觉**。避免 prompts 描述三个竞争视觉元素在单 shot 内。Viewer 一次能 hold 一件事。复杂度来自 sequencing，非填满每帧 |
| 5 | **写停顿**。每个运动描述必须被静止描述平衡。"Camera holds completely static for 4 seconds" 与任何相机运动同等重要。静止传达 confidence |
| 6 | **色温匹配情感 register**。这不是建议 — 是要求。冷色温（5000K+）给分析、距离、揭示内容。暖色温（3200 以下）给亲密、脆弱、怀旧内容。混色温给冲突或未解决紧张 |
| 7 | **字体是视觉，非语言**。Prompt 中包含引语文本时，描述其物理外观（scale、weight、position、animation behavior）与描述人表情同等精确。字体是 costume；动画是 performance |
| 8 | **音频文件 inform prompt；不 dictate**。视觉叙事在静音时应连贯。如果视频需要音频才 make sense，prompt 没完成任务。测试问："听不见这片段的 viewer 在 5 秒内能理解其情感内容吗？" |
| 9 | **结尾是身份**。每个播客视觉的最后 5-10 秒应建立 creator 身份（name、handle、show、episode）。这不是 vanity — 是 conversion 时刻。Viewer 刚感觉了什么；告诉他们去哪找更多 |
| 10 | **多片段 sequencing**。用 2-3 音频文件时，每片段得到自己的视觉弧（opening hook、development、resolution），但所有弧共享统一调色与字体系统。片段间一致性 signal craft；片段内变化 signal dynamism |

---

## 平台适配

### Seedance 2.0
- 完整镜头词汇 + 多 beat 序列
- 5-60s（这是最适合长叙事的品类）
- 用 `@audio1` 引用主音频
- 详细时码标记每个视觉 beat

### 可灵 1.6
- 中文 prompt
- 5-10s 单段
- 适合引语冲击 + 反应镜头
- 强调"对话"、"真实"、"记录感"

### 即梦 3.0
- 极短 prompt
- 5-15s
- 适合 Kinetic Typography 格式
- 9:16 居中字幕

### Sora
- 自然语言叙事
- 5-60s 适合完整高光集锦
- 后期配音完美匹配
- 像写剧本

### Veo 2/3
- 物理准确（自然光、自然材质）
- 5-8s
- 适合 Warm Conversation 与 Abstract Void
- 原生音支持

### Runway Gen-3
- 强 motion control
- 4-10s
- 适合 push-in 与 kinetic text
- 不支持原生音