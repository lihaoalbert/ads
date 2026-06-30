---
name: ad-before-after
description: 生成前后对比与变身视频 prompt。适用于改造揭示、glow-up、改造、装修揭示、健身变化、设计前后、商业增长视觉。触发词：before after、transformation、reveal、glow up、makeover、renovation、redesign、progress、results、前后对比、变身、改造、装修、蜕变。
---

# Before-After · 前后对比/变身视频 Prompt

> 变身内容是社媒最高互动格式。这个 skill 生成能捕获变化完整情感弧的 prompt：紧张、揭示、回报。

---

## 平台与输入规格

**写 prompt 前确定**：

- **主体**：什么在变？（人、房间、产品、品牌、身体、空间、logo、网站）
- **Before 状态**：描写之前 — 调性、条件、心情、颜色、能量
- **After 状态**：描写之后 — 调性、条件、心情、颜色、能量
- **时长**：4s / 6s / 8s
- **比例**：9:16（Reels/TikTok）/ 1:1（feed）/ 16:9（YouTube）
- **转场方式**：hard cut / wipe / morph dissolve / object match / time-lapse compress
- **投放平台**：IG Reels、TikTok、YouTube Shorts、LinkedIn

---

## 材质引用

- `@material[image1]` for "before" 状态图
- `@material[image2]` for "after" 状态图
- `@material[video1]` for 已有变身素材
- `@material[audio1]` for BGM 或 SFX

---

## 平台优化

- **TikTok（9:16）**：1.5s 前必须 hook。2-3s 转场。文字 overlay 在中间 80%。底部 20% 被 UI 遮挡。
- **IG Reels（9:16）**：2s 前 hook。期待更高精致度。封面帧要能作网格图 — 选"after" hero 时刻。
- **YouTube Shorts（9:16）**：2-3s hook。可更长（最长 60s）。描述提供语境。
- **LinkedIn（16:9 或 1:1）**：专业调性。可接受较慢转场。文字 overlay 应包含 metric/result。

---

## 4 种 2 秒 Hook 结构

### 1. The Flash Compare · 闪烁对比

在最初 1.5 秒内快速交替显示 before / after / before。大脑在 viewer 有意识决定看之前就 register 对比。

**Prompt 元素**：`rapid flash cut between [before state] and [after state], alternating twice in the first 1.5 seconds, creating a visual stutter effect that forces viewer attention`

### 2. The Slow Morph · 慢变形

从 after 状态开始。hold 1 秒。然后慢 morph 回到 before。pause。然后 forward morph 回 after。反转制造困惑与好奇。

**Prompt 元素**：`begins on [after state], slow morph backward to [before state] over 1 second, pause, then forward morph to [after state], implying the transformation is reversible and therefore real`

### 3. The Destruction-to-Beauty · 破坏到美

开场最大混乱、凌乱或失调。hold 0.5 秒。然后单一触发事件（手势、响指、开门）启动变身序列。

**Prompt 元素**：`opens on maximum [chaos/mess/dysfunction] state, 0.5 second hold, then [triggering gesture] initiates instant or rapid transformation to [beauty/order/completion]`

### 4. The Timeline Collapse · 时间线折叠

通过极 time-lapse 在前 2 秒显示完整旅程 — 几周或几个月 — 然后 hold 在最终结果。

**Prompt 元素**：`hyper-compressed time-lapse of the full transformation journey in 2 seconds, frantic pace of change, then sudden freeze on the completed [after state] with a sharp focus pull`

---

## 5 种转场技巧

转场是视频的情感峰值。慎重选择。

### Hard Cut
逐帧瞬切从 before 到 after。最大冲击。最适合戏剧化、高对比的变身（gap 巨大）。

- **适用**：装修揭示、身体变化、完整品牌重塑
- **Prompt 元素**：`instantaneous hard cut from [before] to [after] at the exact midpoint of the clip, no transition frames, pure contrast`
- **时机**：放在视频 50-60% 处最大化 buildup

### Wipe
方向性揭示扫过画面，揭开下面 after 状态。wipe 方向有意义：左→右 暗示进步，下→上 暗示成长，斜线 暗示动感。

- **适用**：房间改造、网页重设计、产品包装更新
- **Prompt 元素**：`smooth [left-to-right / bottom-to-top / diagonal] wipe transition revealing [after state] beneath [before state], wipe speed synchronized with the beat of the background audio`
- **时机**：wipe 应 0.3–0.8 秒取决于片长

### Morph Dissolve
before 状态柔溶入 after，短暂共享画面空间。制造情感、梦幻质感。最适合关于成长或疗愈而非修正的变身。

- **适用**：健身变化、个人成长、自然变化、季节变化
- **Prompt 元素**：`soft cross-dissolve morph from [before state] to [after state] over 0.8 seconds, both states share the frame at the midpoint creating an ethereal double-exposure moment`
- **避免**：高对比色彩变化（中点会 muddy）

### Object Match
before 状态中的特定物体（门把手、漆罐、杠铃、before 照片）作视觉枢轴。相机或动作追踪该物体，转场发生在运动中，把 cut 藏在运动里。

- **适用**：产品揭示、教练内容、设计作品
- **Prompt 元素**：`camera tracks [specific object] in continuous motion, transition hidden within the movement at the moment [object] is fully in frame, [before environment] seamlessly becomes [after environment] without breaking the motion`

### Time-Lapse Compress
变身本身以极快速度显示 — 真实素材或模拟 — 把几小时或几个月折叠为几秒。制造努力与进步的内脏感。

- **适用**：施工、健身、创意项目、植物生长、烹饪
- **Prompt 元素**：`extreme time-lapse compression of [transformation process], 10x to 100x speed, motion blur on hands/tools/materials, smooth deceleration to real-time upon reaching the completed [after state]`

---

## 视觉对比策略

对比必须在第一秒内可读。建到每个视觉维度里。

### 灯光：冷到暖

Before 用冷、平、或硬光（阴天 daylight、荧光、blue 偏色）。After 用暖、金、柔光（golden hour、warm 钨丝、烛光）。

- **Before**：`flat overhead fluorescent lighting, cool 5000K color temperature, harsh shadows, clinical`
- **After**：`warm directional light at 3200K, soft golden fill, glowing skin tones, inviting atmosphere`

### 色彩：灰到饱和

Before 用 desaturated、muted、单色调色板。After 用 rich 高饱和色彩爆炸。

- **Before**：`desaturated palette, near-monochrome, drained color, lifeless`
- **After**：`fully saturated vivid colors, rich tones, every surface glowing with color energy`

### 乱到序

Before 显示凌乱、无序、随机、不对称。After 显示清晰、有组织、对称、空间。

- **Before**：`visual chaos — objects at random angles, no clear sightlines, no negative space, cluttered surfaces`
- **After**：`clean geometry, deliberate negative space, every object purposeful, sightlines open and clear`

### 空到满

Before 稀疏、孤独、安静、荒凉。After 有人、有能量、有生气。

- **Before**：`empty room, bare walls, echoing silence, sparse and cold`
- **After**：`space fully realized, personality present in every detail, warm and inhabited`

---

## 揭示镜头技法

### Held Wide Shot · 锁 wide 镜头

锁相机在 wide 画面。不动。让变化发生在静态画面内。静止放大变化的戏剧感。最适合房间改造与外观装修。

> `static wide shot, tripod locked, camera does not move throughout the entire clip, transformation occurs entirely within the fixed frame`

### Push-In Reveal · 推进揭示

从 before 状态 wide 开始。慢推向主体。转场发生在相机到达最近点时。拉远揭示 after 状态已经在位。

> `slow push in from wide to close-up during [before state], transition at closest point, then slow pull back revealing [after state] in full`

### 360 Orbit

相机连续环绕主体。转场发生在相机经过主体后方或下方时，藏在运动里。viewer 看 before，orbit 继续，viewer 看 after。

> `continuous 360-degree orbit around [subject], transition hidden as camera passes [behind/below] at the 180-degree mark, smooth uninterrupted motion throughout`

### Low Angle Rise · 低角升起

相机从地面开始向上看 before 状态。慢升。在顶点或落地时揭示 after 状态。

> `camera begins at floor level, slow vertical rise, [before state] visible at start of rise, [after state] revealed fully at apex of camera movement`

### Split Screen Hold · 分屏 hold

同时在 split screen hold before 和 after 1–2 秒，然后合并到全 after 状态。

> `split screen holds [before state] on left, [after state] on right, crisp vertical dividing line, both equally lit and framed, hold for 1.5 seconds before the dividing line sweeps off frame and [after state] fills the full canvas`

---

## 声音设计：对比音频

音频在变身内容里承担 50% 的情感重量。声音与视觉同步。

### Chaotic to Clean · 乱到净

Before 状态：环境噪音、重叠声、低质量音频纹理（嗡鸣、杂乱、分心）。After 状态：清晰、谐振、单音音频。

> `audio transitions from ambient noise and clutter — indistinct overlapping sounds — to single clear resonant tone at the moment of visual transformation, silence for 0.5 seconds before music enters`

### Silence to Music · 沉默到音乐

Before 状态在近沉默或只有环境音。变身触发音乐进入 — 理想是 beat drop 或旋律进入 — 瞬间转变情感 registers。

> `before state in ambient near-silence, transformation point triggers exact beat drop of [genre: cinematic, trap, acoustic, electronic], music at full volume from the first frame of the after state`

### Low Energy to High Energy · 低能到高能

Before 状态慢节奏音频（如果有）。After 状态 BPM 更高、能量更多、存在感更强。

> `audio BPM doubles at the transition point, before state at 70 BPM ambient, after state at 140 BPM punchy, energy shift is immediate and total`

### Sound Effect Punctuation · 音效标点

在转场精确帧处的单个音效作音频感叹号。

> `single sharp [whoosh / click / snap / unlock sound] precisely synchronized with the visual transition frame, no ambient buildup, just the punctuation`

---

## 完整示例 Prompt

### 示例 1：公寓装修揭示（9:16, 6s）

```
Seedance 2.0 prompt — 6 seconds, 9:16, cinematic realism

Camera: static tripod-locked wide shot of a living room, camera does not move for the entire clip.

Before state (0:00–0:02): empty, rundown apartment living room. Peeling beige paint, cracked
baseboard, single bare bulb hanging from ceiling, cold 5000K light, debris on floor, one broken
chair leaning against far wall. Desaturated palette, near-monochrome. Heavy ambient silence with
faint traffic noise.

Transition (0:02–0:03): a vertical wipe from left to right at a constant pace over exactly 1 second,
the wipe line is a crisp edge with no glow or softness. As the wipe crosses the frame, it reveals
the after state beneath.

After state (0:03–0:06): same room completely transformed. Warm 3200K indirect lighting, full
furniture — linen sofa, wooden coffee table, art on walls, plants. Rich saturated palette, warm
terracotta and deep green tones, golden hour light through new windows. At the exact frame the wipe
completes, a single resonant interior design ambience — soft jazz piano, 90 BPM — begins at full
presence. No fade in. Immediate music onset.

Hold on after state for 3 seconds. Shallow depth of field with gentle focus on sofa texture.
Real-time, no motion.
```

### 示例 2：健身变化 — 身体进步（9:16, 8s）

```
Seedance 2.0 prompt — 8 seconds, 9:16, clean studio aesthetic

Camera: slow push-in from mid-shot to close-up torso, starting wide, ending tight on subject.

Before state (0:00–0:03): person standing facing camera in a home setting. Slouched posture, casual
oversized clothes, poor lighting from single overhead source. Flat body language, eyes slightly
downcast. Muted color palette, shadows heavy, slightly underexposed. Ambient silence. Camera begins
slow push-in.

Transition (0:03–0:04): camera reaches closest point to torso. Morph dissolve over 0.8 seconds —
the before frame and after frame share the screen simultaneously at the midpoint, both at 50%
opacity, creating a brief double-exposure effect before the after takes full presence.

After state (0:04–0:08): same person, same angle. Studio lighting at 45-degree split, warm key light
from the right, cool fill from the left. Confident posture, fitted clothing, direct eye contact with
lens. High muscle definition clearly lit. Rich skin tone saturation. Camera begins slow pull-back from
close-up to wide over these 4 seconds. At the transition point, music begins — trap beat, 140 BPM,
punchy kick on every 2 beats. Hold final wide shot for 1 second before cut.
```

### 示例 3：品牌识别重设计 — Logo 与网站（16:9, 4s）

```
Seedance 2.0 prompt — 4 seconds, 16:9, motion graphics hybrid

Camera: split screen for 2 seconds, then merge.

Before state left panel (0:00–0:02): left half of frame shows old brand. Cluttered logo with drop
shadow and gradient, outdated 2010-era styling. Brand colors: muddy brown and dated gold. Website
mockup visible beneath logo — busy layout, too many elements, no hierarchy. Cold light, desaturated.
Low-quality render texture.

After state right panel (0:00–0:02): right half of frame shows new brand. Same split screen hold.
Clean wordmark logo, confident sans-serif, minimal mark. Brand colors: sharp obsidian and warm cream.
Website mockup below — generous whitespace, strong typographic hierarchy, one clear CTA visible.
Warm directional light.

Transition (0:02–0:02.3): the vertical dividing line between panels begins to move right to left at
high speed — a fast wipe that takes 0.3 seconds — sweeping the before state off screen, allowing the
after state to expand and fill the full 16:9 frame.

After state full frame (0:02.3–0:04): new brand identity fills the entire screen. Website mockup
animates in — hero text types itself character by character over 1 second. Logo pulses once gently
with a single soft radial glow. A single clean UI click sound fires at 0:02.3 synchronized with the
wipe completion. Then silence. Hold on full frame until cut at 4 seconds.
```

### 示例 4：Glow-Up 个人风格揭示（9:16, 6s）

```
Seedance 2.0 prompt — 6 seconds, 9:16, fashion editorial quality

Camera: 360-degree orbit at chest height, continuous motion throughout the full 6 seconds.

Before state (0:00–0:02.5): person wearing everyday casual clothes — oversized hoodie, sweatpants,
hair undone, minimal grooming. Natural indoor light, flat and directionless. Palette is muted neutrals.
Camera is mid-orbit at the front of the subject, moving left. Expression is relaxed, unaware.

Transition (0:02.5): camera continues orbit, passing behind the subject. The transition is hidden
entirely within the continuous rotation as the camera passes behind the body. This is the cut point
— hidden in motion.

After state (0:02.5–0:06): as the camera re-emerges from behind the subject, the same person appears
in a full styled look — tailored outfit, styled hair, intentional accessories, expressive makeup or
grooming. Two directional studio lights at 45 degrees create strong modeling on the face and garment.
Palette shifts to rich, high-contrast editorial colors. The moment the camera clears the back of the
subject and reveals the styled look, a bass-heavy 140 BPM beat drops. The subject's expression is now
confident and direct-to-lens. Camera continues orbit for another 180 degrees — a full front-to-back-to-
front journey — completing the reveal at the 6-second mark.
```

---

## 10 条 Prompt 规则

| # | 规则 |
|---|---|
| 1 | **陈述精确转场帧**。Seedance 需要知道转场何时发生。总是指定时间戳："transition at 0:03" |
| 2 | **before 和 after 同样具体**。强 before 描述与强 after 一样重要。before 模糊，对比 collapse，揭示失冲击力 |
| 3 | **灯光温度数值化**。"warm" "cool" 不够。用 Kelvin："2700K warm tungsten"、"5000K flat daylight"、"6500K cool overcast" |
| 4 | **转场锚到相机运动或动作**。自由漂浮的转场看起来 unearned。把转场系到：手势、相机运动完成、物体过镜头、开门 |
| 5 | **音频 onset 同步视觉转场帧**。明确陈述："music begins at the exact frame of transition" |
| 6 | **比例与时长写在 prompt 顶部**。Seedance 2.0 需要这些作 framing 指令 |
| 7 | **不描述情绪 — 描述产生情绪的条件**。不写"viewer feels excited"。写"harsh fluorescent light becomes warm golden-hour glow" |
| 8 | **以 after 状态 hold 结尾**。最后一帧应是 after 状态最佳帧，hold 至少 0.5 秒。这是可分享 thumbnail 帧和 dopamine 投递帧 |
| 9 | **用转场藏努力，不炫技**。最佳变身转场不可见。viewer 应被 after 状态惊到，不是被 wipe 惊到。怀疑时用 hard cut 或 motion-hidden object match |
| 10 | **每段一次变身**。不要在单段里堆多个变身时刻（除非明确用 Timeline Collapse 结构）。多个揭示互相稀释。一个 before、一个 after、一个最大对比时刻 |

---

## 平台适配

### Seedance 2.0
- 完整镜头词汇 + 转场描述
- 4-15s，720p
- `@image1` `@image2` 引用 before/after 静态图
- BGM 用 `@audio1`

### 可灵 1.6
- 中文 prompt
- 强调"对比"、"变化"、"转场"
- 5-10s
- 适合"before + 单一 cut + after"结构

### 即梦 3.0
- 极短 prompt
- 5-15s
- 适合极简"前后 flash cut"概念

### Sora
- 自然语言叙事
- 5-60s 适合完整变身前中后
- 后期配音
- 像写剧本

### Veo 2/3
- 物理准确（运动模糊、液体、流体）
- 5-8s，4K
- 适合 time-lapse compress 模式

### Runway Gen-3
- 强 motion control
- 4-10s
- 适合 360 orbit + object match 转场