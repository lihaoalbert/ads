---
name: ad-faceless-channel
description: 生成无脸频道视频 prompt（不露脸）。适用于 faceless YouTube 频道、无脸 TikTok、匿名 creator 内容、旁白驱动视频、stock-footage 风格 AI 内容、b-roll 视频。触发词：faceless、no face、anonymous、narration、stock footage、b-roll、background video、voiceover、无脸、旁白、空镜。
---

# Faceless Channel · 无脸频道视频 Prompt

> 无脸 = 用环境讲故事。镜头就是 narrator。

## 平台与输入规格

| 字段 | 描述 | 示例 |
|---|---|---|
| **Topic** | 主题 | "硅谷银行倒闭" |
| **Platform** | 平台 + 比例 | YouTube 16:9 / TikTok 9:16 |
| **Duration** | 时长 | 5s / 8s / 10s |
| **Mood** | 情绪 | cinematic / moody / energetic |
| **Style** | 视觉语言 | documentary / motion graphics / aesthetic |
| **Sound priority** | 旁白优先还是音乐优先 | narration-first |
| **Hook type** | 开场模式 | visual metaphor / data reveal / satisfying loop |

**Seedance prompt 结构**：
```
[场景描述] — [镜头运动] — [灯光] — [氛围] — [动作细节] — [声音方向]
```

每个 prompt 块 15-25 行，覆盖：场景、镜头、灯光、时码、动作、声音。

---

## 无脸内容的三条法律

1. **屏幕永不静止** — 每秒都有运动（镜头、主体或两者）
2. **第一帧是 thumbnail** — 开场镜头必须能独立吸引人
3. **灯光是 character** — 没有脸，情绪来自色温、对比、阴影

---

## 4 种 2 秒 Hook 模式

| 模式 | 描述 | 视觉执行 | 适用 |
|---|---|---|---|
| **Visual Metaphor** | 强大图像象征整个视频论点 | Extreme close-up 燃烧美元，然后拉远到 city skyline | 金融、商业、历史 |
| **Data Reveal** | 数字或统计以视觉戏剧方式出现 | Counter 快速旋转然后 freeze 在 shock 数字上 | 新闻、教育、统计 |
| **Satisfying Loop** | 无缝催眠运动在 swipe 决策前锁住眼睛 | 流体倾倒、沙子下落、云滚动 | 冥想、ASMR、美学 |
| **Impossible Scene** | 物理不可能或超现实视觉制造即时好奇 | 海底城市、摩天楼中庭里快速生长的森林 | 科幻、思辨、"what if" |

---

## 4 种视觉风格模板

### 1. Cinematic B-Roll（电影 b-roll）

**适用**：纪录、历史、金融、犯罪、地缘政治

- Color grade：teal-orange 或 desaturated + 选择性色彩 pop
- Depth of field：shallow — 总有一层 soft
- 构图：rule of thirds 严格、负空间留给文字
- 运动：慢推和 parallax reveal，避免手持抖动
- 纹理：film grain overlay 15-20% 不透明度
- **关键规则**：同一视频不重复同角度

### 2. Motion Graphics Hybrid（动效混合）

**适用**：科技解说、startup 拆解、教程

- 实拍环境 + 浮动 UI 元素、数据流、粒子系统
- 调色板：黑底 + 霓虹强调色（电蓝/热粉/酸橙）
- Typography：kinetic text 与旁白节拍同步
- 运动：3D 元素 orbit，环境背景慢转
- 光源：内部 — 发光元素、屏幕、全息
- **关键规则**：每个数据点都要视觉表现

### 3. Ambient Aesthetic（环境美学）

**适用**：心态、生产力、study-with-me、lo-fi、健康

- Color grade：warm golden hour、cool twilight、或单色 + 单一色彩 pop
- 运动：极慢 — 漂浮、呼吸、永不着急
- 主体：咖啡蒸汽、雨打窗户、翻页、烛焰、霓虹反射
- 镜头：imperceptible 推进或极慢 orbit；无 < 3s 的切
- 声音：环境声先，音乐是次要纹理
- **关键规则**：每帧都应可作 wallpaper

### 4. Documentary Reconstruction（纪录重建）

**适用**：真实犯罪、历史、调查新闻、案例研究

- Color grade：desaturated、略 green 偏（found footage 感）；或高对比黑白
- 镜头：handheld simulation 微漂（不是抖）；偶有监控画面
- 主体：暗示存在的空位置 — 椅子、文件、手机屏幕
- 光：受 in-scene sources 驱动（台灯、手机、街灯通过百叶）
- Typography：timestamps、case numbers、location tags 用 Courier New
- **关键规则**：不露脸；通过物体和痕迹暗示人

---

## 镜头运动库

### Push & Pull
- **Slow push-in（8-10s）**：制造建立紧张。用于揭示和递进的旁白
- **Pull-back reveal**：从细节 tight 开始，扩展显示规模。最佳 hook 技法
- **Crash zoom**：突然快速推进到单一元素。强调数据点或冲击数据

### Orbit & Rotate
- **Slow orbit（360° 10-15s）**：产品、architectural 主体、3D 元素
- **Partial orbit（45-90°）**：显示 depth 不迷失。静态主体 + 环境
- **Tilt orbit**：orbit 同时 tilt up/down — 制造发现全 scale 感

### Float & Drift
- **Horizontal drift**：imperceptible 横向移动跨 landscape 或 interior
- **Vertical drift up**：慢升起通过雾、烟、cityscape
- **Vertical drift down**：descend 进入场景

### Parallax & Depth
- **Layer parallax**：前景比背景动得更快
- **Focus pull**：焦点从前景转到背景（或反）

### 无脸专属签名
- **The slide-and-reveal**：相机水平移揭示新场景元素
- **The breathe**：living still — 给静态 shot 加微运动（0.5% 漂移 + 微 zoom）
- **The linger**：相机到达 subject 后 hold 2s 才开始继续运动

---

## 灯光剧本

### Moody Atmosphere
- 最多 1 个 key light source，其他全是深 shadow
- 色温 2700K-3200K（烛光到钨丝）
- 帧内 practical lights（灯、屏幕、霓虹）加真实感
- **适用**：真实犯罪、调查、深夜美学、阴谋解说

### Clean Product
- Soft diffused light from camera-left/right + 弱 fill
- 色温 5500K-6500K（daylight 到 cool daylight）
- High-key 但不过曝；保留 shadow 制造 dimension
- **适用**：tech review、unboxing、tutorial、SaaS 解说

### Nature Documentary
- 只 available light — golden hour, blue hour, overcast
- 高 dynamic range：亮高光、rich shadow；不 crush blacks
- golden hour 接受 lens flares
- **适用**：环境主题、旅游、科学、野生动物、哲学

### Urban Night
- 混合色温 — 霓虹、钠灯、LED 屏幕
- 高亮颜色对比：magenta/cyan, orange/blue
- 湿表面反射使光源翻倍
- **适用**：金融、城市生活、夜生活、24 小时新闻

---

## 声音设计 · 两种方法

### Narration-First
旁白承载所有信息。视觉图解和强调。

- 音乐音量：旁白下 10-15%，自然间断 swell 到 30%
- SFX：微 ambient beds（room tone, city hum, wind）；只在主节拍 punctuation
- 音乐选择：无 vocal、无强旋律 — 质感 pad 和微节奏
- 剪辑节奏：切在旁白节拍，不在音乐节拍
- 转场：音频 crossfade 先，然后视觉 cut 跟 2-4 帧

### Music-First
音乐是主干。旁白（如有）drops 在音乐短语间。

- 音乐音量：无旁白 60-70%；人声下压到 25%
- SFX：层叠质感声音补充（lo-fi 配 vinyl crackle，ambient electronic 配雨声）
- 剪辑节奏：每个 cut 落在 kick、snare 或音乐短语边界
- 转场：whoosh/swipe sounds 在 cut 处；risers 在场景变化前
- **适用**：美学频道、study-with-me、蒙太奇、纯 ambient 频道

---

## 完整示例 Prompt

### 示例 1：Finance Channel（YouTube 16:9）

```
TOPIC: 2008 金融危机
STYLE: Cinematic B-Roll + Documentary Reconstruction
HOOK: Visual Metaphor
SOUND: Narration-first

OPENING FRAME (0:00–0:02):
Extreme close-up 单个红色 chess king piece tipping 慢动作，falling onto reflective black surface,
camera follows it down real-time — shallow DOF, 一切背景模糊成 warm bokeh circles —
无声音除了 growing hum of low string note。

PULL-BACK REVEAL (0:02–0:05):
Camera pulls back slowly 揭示 chess king 被 dozens of fallen pieces 包围 in abandoned boardroom table —
overhead fluorescent lights flicker once — color grade desaturates 到 near-monochrome + faint green tint。

ENVIRONMENT ESTABLISH (0:05–0:08):
Slow horizontal drift left 沿 boardroom table 长度 — 空 coffee cups, scattered papers, disconnected phone receiver —
camera settles on floor-to-ceiling windows 揭示空 city street below at dawn。

MOTION NOTE:
所有相机运动 < 0.3% per frame — 场景 feels frozen in time, held in suspension。
无 handheld drift。只 parallax between table edge and city window。

LIGHTING:
Practical fluorescent flicker inside (tungsten, 3200K, 略 green), counterbalanced by cool dawn light (7000K) from window —
两个温度在 table edge 碰撞，创造 visible color split line。

SOUND DIRECTION (narration-first):
Narration enters at 0:03 over pull-back。Music bed: low cello drone + single sustained piano note decays slowly。
无 drums。无 melody。Ambient SFX: fluorescent buzz, distant city traffic muffled through glass, faint paper shuffling once。
```

### 示例 2：Tech/AI Channel（TikTok 9:16）

```
TOPIC: AI 如何取代白领工作
STYLE: Motion Graphics Hybrid
HOOK: Data Reveal
SOUND: Music-first

HOOK FRAME (0:00–0:02):
黑屏 — 然后单 white number "0" 在中心 3D 化 materializes, extruded type, 漂浮在 dark space —
它 rapid counter-spins 上升通过 10, 100, 1,000 — freezes at "4,000,000" in electric blue, number glowing and pulsing once —
camera 开始 slow orbit around number as particle streams flow out from edges。

ENVIRONMENT REVEAL (0:02–0:05):
Camera orbits backward 然后 "4,000,000" 整合入 3D data visualization — cityscape of bar charts and flowing data streams —
below number, text materializes in white: "jobs automated in 12 months" — camera 继续 orbiting at 0.5 degrees per frame。

CONCEPT VISUALIZE (0:05–0:08):
Camera descends 入 data cityscape — buildings made of stacked icons representing job categories (lawyer, accountant, coder, writer) —
as camera moves through each district, icons dissolve into particle dust 向上流, 替换 by glowing AI nodes forming connection meshes。

LIGHTING:
全内部 — neon blue and violet from data streams, hot white from number display, 深 black background。
无 ambient fill。Hard edge shadows from every element。
Color pops: electric blue (AI elements), desaturated grey (human-job icons before dissolution)。

SOUND DIRECTION (music-first):
Music: dark electronic with sharp hi-hat pattern — cut 落在 downbeat。
Counter spin SFX on number reveal (0:00–0:02): mechanical ticker tape sound。
Camera orbit has subtle whoosh。每个 dissolving job icon gets brief soft chime。
Narration（如使用）：drops at 0:05 in musical gap。
```

---

## Prompt 规则

**硬规则**：
1. 不描述人脸、直接对镜头的手或暗示 creator 在屏幕上
2. 每个场景必须有可见运动源（相机、主体、粒子、光、环境元素）
3. 状态每个光源的色温（Kelvin 或清晰描述）
4. 总是指定相机运动带速率描述："imperceptible" / "slow" / "medium" / "rapid"
5. 总是以声音方向块结尾

**质量规则**：
6. 前 2 秒必须匹配 4 种 hook 模式之一
7. 户外/环境 shot 提景深
8. 9:16 时关键视觉元素垂直居中（上下 15% 被 UI 遮）
9. 用具体色温数字（3200K、6500K）不用模糊"warm" "cool"
10. 不写"beautiful" "stunning" — 描述创造该印象的具体视觉

---

## 平台适配

### Seedance 2.0
- 完整 15-25 行 prompt
- 详细 camera + lighting + sound
- 4-15s

### 可灵 1.6
- 中文 prompt
- 强调场景、物体、灯光
- 5-10s

### 即梦 3.0
- 极短
- 5-15s
- 适合简单 b-roll

### Sora
- 自然语言叙事
- 5-60s 适合纪录片风格

### Veo 2/3
- 物理真实（粒子、液体、火）
- 5-8s

### Runway Gen-3
- 强 motion
- 4-10s
