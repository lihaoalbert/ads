---
name: ad-ai-avatar
description: 生成 AI 数字人与虚拟形象视频 prompt。适用于虚拟代言人内容、数字孪生视频、AI 主播片段、avatar 营销、虚拟影响者内容。触发词：avatar、digital persona、virtual presenter、AI character、digital twin、virtual influencer、synthetic media、animated spokesperson、虚拟人、数字人、AI 主播、虚拟形象。
---

# AI Avatar · AI 数字人视频 Prompt

> 完整系统：从照片级真实数字人到风格化 3D 角色。包括 hook 模式、环境设计、镜头、灯光、音频。

---

## 平台与输入规格

**写 prompt 前收集**：

**角色定义**
- Avatar 风格：照片级真实人 / 风格化 3D / 2D 动画 / 抽象几何
- 性别呈现、年龄段、视觉身份描述
- 肤色、头发、穿着、参考美学
- 人格 register：公司、俏皮、权威、未来、温暖

**内容目的**
- 用途：产品 demo、品牌代言人、教育内容、虚拟影响者 post、销售视频、入职片段
- 投放平台：IG Reel、YouTube、LinkedIn、TikTok、官网 hero
- 期望情感响应：信任、兴奋、好奇、向往

**技术要求**
- 时长：2-4s / 6-10s / 15-30s
- 比例：9:16 竖屏 / 16:9 横屏 / 1:1 方形
- 运动强度：静态微动 / active gestures / high-energy

**品牌约束**
- 调色板或禁用色
- Avatar 应视觉体现的品牌关键词
- 风格参考（电影、游戏、其他 AI avatar）

---

## 核心哲学：避开 Uncanny Valley

**Uncanny valley 问题** = 当合成人看起来几乎真实但不够时大脑触发的心理不适。眼睛不追踪。皮肤缺微纹理。运动流畅但错。

### 两条可靠的退出路径

**路径 1**：完全照片级真实。推到皮肤 subsurface scattering、眼睛湿润度、微表情、毛发 fidelity 跨过大脑接受阈值。需要明确 prompt 语言：`hyper-photorealistic skin texture` / `subsurface light scattering on face` / `wet corneal reflection` / `micro-expressions` / `natural breath movement`。

**路径 2**：承诺风格化。清晰风格化的角色 — 3D 卡通、cel-shaded、几何 — 永远不会触发 uncanny valley，因为大脑从不期待生物真实。**拥有 artifice**。让它美且内部一致。

**危险区**：中间地带 — 明显被渲染但追求真实未达到。**避免半吊子**。要么完全推到照片真实，要么完全进入定义明确的非真实美学。

### 反 uncanny valley 附加规则
- 描述眼睛运动必描述眨眼时机
- 总是指定手势中的自然重量与动量
- 避免"完美对称" — 真脸不对称
- 包含微缺陷：一缕头发偏位、微笑轻微不对称
- 用真实环境交互 ground avatar：光衰减、阴影接触、头发受细微气流影响

---

## 4 种 Avatar 风格光谱

### Photorealistic Human · 照片级真实

商业与 B2B 内容最有说服力。针对代言人视频、证言、品牌大使。

**Prompt 标记**：`photorealistic digital human` / `hyper-realistic skin with visible pores` / `subsurface scattering skin shader` / `natural asymmetry in facial features` / `wet corneal highlight` / `professional studio grooming` / `fine hair strands rendered individually`

**适用**：SaaS 产品 demo、金融服务、医疗、电商代言人
**风险**：最高 uncanny valley 暴露 — 要求最大保真度或换风格

### Stylized 3D Character · 风格化 3D

独特人格 + 艺术意图。强品牌身份潜力。完全避开 uncanny valley。

**Prompt 标记**：`stylized 3D character with smooth simplified geometry` / `large expressive eyes` / `exaggerated proportions with cartoon appeal` / `cel-shaded render` / `clean edge lighting` / `Pixar-adjacent character design` / `bold color palette skin tones`

**适用**：消费品、游戏、娱乐、app、年轻人产品
**风险**：对严肃 B2B 内容可能感觉低信任 — 校准风格到受众

### 2D Animated · 2D 动画

平面或半平面插画角色带运动。高度独特，适合社媒和解释内容。

**Prompt 标记**：`2D animated character in motion graphics style` / `flat illustration aesthetic` / `bold outline strokes` / `limited animation with expressive poses` / `vector art quality` / `anime-influenced design` / `looping idle animation`

**适用**：EdTech、效率工具、startup 解释、社媒内容
**风险**：难以传达面部细微 — 依靠肢体语言和 motion design

### Abstract / Geometric · 抽象/几何

Avatar 不是人形而是几何实体 — 粒子系统、流体模拟、晶体结构 — 通过运动和光通信。最实验性。

**Prompt 标记**：`abstract digital entity formed from particles of light` / `geometric crystalline structure with inner luminescence` / `fluid simulation avatar morphing between states` / `data visualization made sentient` / `void-space entity with no fixed form`

**适用**：科技公司、AI 产品、概念内容、高概念品牌片
**风险**：低 relatability — 配明确 voice-over 或文字 overlay

---

## 4 种 2 秒 Hook 模式

### The Glitch-to-Perfect · 故障到完美

视觉腐败开场 — 静电、扫描线、碎片像素、数字 artifact — 然后解析为干净、confident avatar。传达：合成起源、premium 输出。

**Prompt 语言**：`opens with heavy RGB chromatic aberration and scan line distortion, digital glitch artifacts fragmenting the face, resolves at 1.5 seconds into pristine clarity, sharp focus snapping to perfect render quality`

**适用**：发布 AI 产品、宣布新技术、建立 digital-native 品牌身份

### The Digital Birth · 数字诞生

Avatar 从无物化 — 粒子装配、wireframe 填充、数据流汇聚成形态。传达：创造、涌现、未来。

**Prompt 语言**：`avatar assembles from scattered luminous particles converging to a central point, wireframe mesh fills with texture and color, form resolves from abstract to fully rendered in under two seconds, volumetric glow during formation`

**适用**：产品发布、品牌 debut 视频、起源故事内容、intro 序列

### The Style Morph · 风格变形

Avatar 快速转变视觉风格 — sketch → 3D → 照片级真实，或多种艺术风格序列 — 然后落定到最终定义外观。传达：多功能性、创造力、范围。

**Prompt 语言**：`avatar transitions through four visual styles in rapid succession: pencil sketch, flat 2D illustration, stylized 3D, photorealistic render, each held for 0.4 seconds, final state held as primary look, transitions use dissolve with chromatic fringing`

**适用**：创意机构、设计平台、AI 工具、内容创作产品

### The Fourth Wall Break · 第四面墙打破

Avatar 与相机直接、刻意眼神接触，制造个人 address 即时印象。可以 mid-gesture 或 mid-sentence 开始 — in media res。传达：直接、confidence、存在。

**Prompt 语言**：`avatar turns to face camera directly with deliberate intention, locks eye contact with subtle confident smile, slight lean forward, no introduction or preamble, as if resuming a conversation`

**适用**：销售内容、教练产品、高转化落地页视频、个人品牌内容

---

## 5 种环境设计

### Void / Abstract Space · 虚空/抽象

Avatar 存在于纯黑、纯白、或有微妙环境效果（雾、粒子、光束）的梯度虚空中。最大焦点在角色。最小分心。

**Prompt 语言**：`infinite dark void background, subtle volumetric fog at floor level, no horizon line, directional key light from upper left, ambient fill light from right, deep shadows behind avatar`

**适用**：premium 产品发布、极简品牌、close-up 代言人内容

### Virtual Studio · 虚拟演播室

清晰设计、有品牌的演播室/内容工作室环境 — 但数字。可包含品牌色洗、抽象建筑、浮动图形元素。

**Prompt 语言**：`virtual broadcast studio environment with clean geometric architecture, brand color accent lighting on background panels, subtle depth-of-field blur on background, professional lighting rig casting clean key light, polished floor with soft reflection`

**适用**：B2B、SaaS、媒体公司、专业服务

### Futuristic Office / Corporate Space · 未来办公

可识别工作空间 — 桌子、窗、架 — 但用未来设计语言提升。把 avatar ground 在专业 context 同时 signal 技术进步。

**Prompt 语言**：`near-future office environment with clean architectural lines, large floor-to-ceiling window with city view, ambient blue-white environmental light, holographic display elements visible in background, depth-of-field blur keeping avatar in sharp focus`

**适用**：企业、金融、领导力内容、thought leadership

### Neon Cyber Environment · 霓虹赛博

高对比城市数字环境 — 霓虹走廊、数据中心、发光地板格栅、cyberpunk 建筑。高能量、高视觉冲击。

**Prompt 语言**：`neon-lit cyberpunk environment with deep shadows and saturated color pools of magenta and cyan, glowing geometric floor grid extending to horizon, electric particle effects drifting through air, haze atmosphere with volumetric light shafts`

**适用**：游戏、crypto/web3、年轻人品牌、娱乐、科技 startup

---

## Avatar 内容镜头技法

**构图基础**：
- Close-up（脸填画面）：最大信任与亲密 — 适合直接 address 与情绪时刻
- Medium（胸部以上）：最多功能 — 同时显示手势、表情、上半身
- Wide（全身）：建立角色尺度与存在 — 适合动作或环境揭示
- 三分法：把 avatar 眼睛放上三分之一水平线 — 避免死中除非有意

**镜头运动词汇**：

**Slow push-in**：建立预期与亲密。`Camera slowly pushes in from medium to close-up over 4 seconds, no shake, smooth dolly motion`

**Ken Burns on static frame**：从静帧创造生命。`Subtle slow zoom in with slight rightward drift, mimicking handheld documentary intimacy`

**Orbit / arc move**：揭示 avatar 三维性。`Camera arcs 30 degrees around avatar from left to right at shoulder height, smooth constant speed, avatar rotates slightly to maintain eye contact`

**Reveal push**：avatar 在相机运动中揭示。`Camera starts on environment detail, pushes forward to reveal avatar in foreground, avatar turns to address camera at full reveal`

**Match cut / style cut**：avatar 持姿势完美切到不同风格或角度。需要指定切点要持的精确姿势

**景深指南**：
- 照片级 avatar：总是指定浅景深 — 读作电影感，提升感知质量
- 风格化 avatar：可更锐聚焦 — 视觉世界倾向 graphic 清晰

**Prompt 语言**：`f/1.8 equivalent shallow depth of field, background in soft bokeh blur, avatar in sharp focus from eyes to chin`

**稳定语言**：
- 权威与信任：`locked-off tripod shot, zero camera shake`
- 能量与即时性：`subtle handheld movement, barely perceptible breathing motion on camera`
- 电影感 premium：`smooth gimbal-stabilized movement, fluid and controlled`

---

## Avatar 内容灯光

### Holographic Glow · 全息发光

Avatar 发出或被发光能量围绕 — 霓虹、生物光、数据光。强 signal AI/数字本质。

**Prompt 语言**：`avatar lit from within by soft blue-white holographic glow, light emanating from chest area and face, ambient environmental light fills from all sides evenly, subtle rim light of electric cyan outlines the silhouette, no hard shadows`

### Studio Clean · 演播室干净

专业三点布光。key、fill、rim。商业代言人内容标准。

**Prompt 语言**：`professional three-point lighting: strong key light from upper left at 45 degrees, soft fill light from right reducing shadow contrast, tight rim light from behind right creating clean separation from background, color temperature 5600K daylight-balanced`

### Neon Rim · 霓虹边光

从背后的硬彩色 rim 光制造戏剧性剪影与强 graphic 身份。背景色 bleed 到主体。

**Prompt 语言**：`neon rim lighting with magenta light from behind left and cyan from behind right, strong color separation, dark front face with colored halo around silhouette, moody underexposure on face revealing only key features`

### Volumetric Atmosphere · 体积大气

光作为物理物质行为 — 雾、霾、灰尘粒子捕获光束。创造深度、大气、电影感。

**Prompt 语言**：`volumetric light shafts cutting through atmospheric haze at 45-degree angle, dust and particle matter visible in light beams, soft falloff from bright to dark, environmental light wrapping avatar with soft fill from bounced volumetric scatter`

**照片级 avatar 专属灯光规则**：
- 总是包含眼睛 catch light — 小 specular 高光
- 指定皮肤与彩色光交互：`warm amber light warming skin to golden tones`
- 避免平正面光 — 消除让渲染感觉真实的三维性
- 包含 avatar 与环境间 shadow 方向一致性

---

## Avatar 内容声音设计

### 合成声音整合

声音方向标记必包含在 prompt 或制作笔记中：
- `Voice has measured, authoritative cadence with subtle warmth`
- `Speech pace is deliberate — one beat pause before key statements`
- `Slight synthetic processing on voice: clean reverb tail, light high-frequency shimmer`
- `Voice texture is clear and close-mic'd, no room ambience`
- `AI-native voice quality: intelligible, precise articulation, slight harmonic brightness`

### Digital Ambient · 数字环境

要指定的纹理：
- `Sub-bass hum of active server infrastructure, very low level`
- `High-frequency tonal shimmer suggesting energy fields`
- `Subtle digital breathing sound: periodic soft clicks and chirps`
- `Near-silence with occasional data-ping transient`
- `Low-level static white noise suggesting signal presence`

### Futuristic Music · 未来音乐

音乐方向标记：
- `Minimal electronic score with synthetic textures, no live instruments`
- `Tempo-matched to avatar's speaking rhythm, approximately 90 BPM`
- `Cinematic trailer energy: percussive hits synchronized to visual cuts`
- `Ambient generative music: evolving pads, no melodic line, pure atmosphere`
- `Clean tech-house pulse at low level, provides forward momentum without distraction`

**AI avatar 声音设计原则**：声音应感觉被设计，非有机。真实世界环境（鸟、交通、HVAC）破坏数字世界效果。**每个声音元素都应感觉有意且合成**。

---

## 平台优化

- **TikTok（9:16）**：高能量，快切可接受。风格化 3D 或 2D avatar 表现最好。15s 以下
- **IG Reels（9:16）**：期待更高视觉精致。照片级 avatar 在此效果好。封面帧必须清晰显示 avatar
- **YouTube（16:9）**：长格式，更多 establishing shot 空间。企业/教育用例
- **LinkedIn（16:9 或 1:1）**：专业、企业适当。只照片级。微妙动画、极简视觉特效

---

## 完整示例 Prompt

### 示例 1：SaaS 产品代言人（照片级）

```
Photorealistic AI avatar of a professional woman in her early 30s, South Asian appearance,
shoulder-length dark hair, wearing a sharp minimal blazer in charcoal, positioned center-frame
in medium shot from chest up.

Avatar is placed in a virtual studio environment: clean architectural background with frosted
glass panels catching diffuse blue-white ambient light, polished light floor with subtle
reflection of subject, background held in soft bokeh blur.

Lighting: professional three-point setup — strong key light from upper left at 45 degrees, warm
fill from the right reducing shadow contrast, thin rim light from behind creating clean
silhouette separation from background. Color temperature 5600K.

Camera: static tripod shot at eye level, no movement, locked and authoritative. Shallow depth of
field with background in smooth bokeh.

Avatar's expression is open and confident — slight genuine smile, direct eye contact with camera,
a catch light visible in both eyes. Subtle asymmetry in the smile. A single strand of hair rests
slightly displaced to the right, adding naturalism.

At frame open she has just finished a thought and takes a brief natural breath before beginning
to speak. Head has a slight, natural tilt of attentiveness. No glitch effect — clean professional
entry.

Skin rendered with visible pore texture, subsurface light scattering at cheek and brow areas,
natural lip moisture highlight, eye corneal wetness with point source reflection.

Micromotion: almost imperceptible chest movement from breathing, barely visible blink at second 2,
slight weight shift that creates minimal shoulder movement. Everything reads as alive, not frozen.

Color grade: clean and cool, slight desaturation, professional broadcast color treatment.
```

### 示例 2：虚拟影响者 Hook（风格化 3D、数字诞生 hook）

```
Stylized 3D avatar character: gender-neutral presentation, large luminous eyes with teal irises,
smooth simplified skin geometry with clean subsurface warmth, short silver hair rendered in
individual strands, wearing a graphic oversized jacket in deep purple with gold accent trim.

Opens with The Digital Birth hook: scattered luminous gold and teal particles in void space,
drifting inward as if being called together, density increasing, wireframe mesh of the
character's face emerging at center, particles filling in surface texture, color and detail
resolving over 1.8 seconds into the fully rendered stylized avatar.

At full resolution the avatar opens its eyes — both irises catch light simultaneously — and looks
directly into the camera with a slow, deliberate smile. This moment is held for 0.5 seconds in
silence before any other motion.

Environment: pure void background, deep black with barely visible particle drift, no horizon,
rim lighting of teal from behind left and gold from behind right creating dual-color silhouette
framing that matches character palette.

Camera: medium close-up, centered, no movement during formation sequence, then very slow push-in
beginning at full resolution moment, arriving at close-up by second 5.

Lighting: rim glow from environment colors, soft fill from below and in front, no hard shadows
on face — clean, graphic, beautiful.

Music/sound: during particle formation, high-frequency shimmer building in intensity, resolving
to a single clean synth tone at full avatar reveal. Then minimal electronic ambient pulse begins
beneath subsequent content.

Cel-adjacent render with clean edge highlights, smooth gradient skin tones, bold stylistic
intentionality throughout. Never attempts photorealism.
```

### 示例 3：AI 主播、企业科技发布（未来、第四面墙打破 hook）

```
Photorealistic digital human avatar, male, mid-40s, Northwestern European appearance, close-cropped
dark hair with salt-and-pepper at temples, wearing a clean white shirt under a structured dark
navy jacket, no tie. Commands immediate authority.

Opens in media res with The Fourth Wall Break: avatar is already mid-turn toward camera, as if he
became aware of our presence. He completes the turn in the first 0.8 seconds, makes direct,
unhurried eye contact, and leans forward almost imperceptibly — the body language of a person with
something important to say, not a presentation to deliver.

Environment: near-future corporate interior, large window occupying the entire background,
out-of-focus cityscape in deep-focus bokeh, the room's architecture is clean and minimal — single
floating desk edge visible at frame right, ambient indirect ceiling light from above, blue-hour
exterior light bleeding through window glass and catching the side of his face.

Lighting: ambient daylight from window provides cool atmospheric fill, key light from left at
45 degrees slightly warmer to balance the cool ambient, crisp but narrow rim light from the
window side. High dynamic range — bright window, controlled shadows on face, catch light
clearly visible in both eyes.

Camera: low eye-level camera — slightly below eyeline, reinforcing the subject's authority. After
initial static hold (0–3 seconds), a nearly imperceptible slow push-in begins, arriving 8%
closer by second 10. This movement is felt subconsciously, not noticed.

Skin: maximum photorealistic fidelity — visible pore texture, subsurface warmth at cheeks and
forehead, five o'clock shadow rendered at individual hair level, natural lip texture, oil/moisture
on brow area.

Micromotion: regular natural blinks every 3–4 seconds, subtle jaw movement as if processing a
thought before speaking, minimal but present chest breath movement, a very slight asymmetric
quality to his resting expression — the face of someone thinking, not posing.

Sound: room ambience is complete silence except for a very low server-hum that suggests he exists
at the intersection of physical and digital. No music until he begins speaking.

Color grade: slightly desaturated with lifted blacks, clean digital cinema aesthetic, neutral
whites, no stylization that would undermine the photorealistic character intent.
```

---

## 10 条 Prompt 规则

| # | 规则 |
|---|---|
| 1 | **承诺风格 lane 并坚持**。照片写实与风格化之间的混合信号产生 uncanny valley。每个细节服务同一美学目标 |
| 2 | **描述活着，不完美**。完美对称、冻结表情、静止读作死或被渲染。包含不对称、微动、不完美、呼吸。"一缕头发偏位"对比 5 句关于渲染质量的描述做更多 |
| 3 | **眼睛锚定一切**。眼睛是 viewer 首先评估可信度与连接的。总是指定：catch light 存在、虹膜色与纹理细节、corneal 湿润度、自然眨眼时机、gaze 方向 |
| 4 | **把 avatar ground 到环境**。Avatar 通过光与阴影与环境交互 — 窗光应落在皮肤上、霓虹环境应 tint avatar 脸。漂浮在背景前的角色读作 composite 非存在 |
| 5 | **镜头语言是角色语言**。相机如何框和围绕 avatar 移动在角色做事前就传达人格与状态。锁死 shot 说权威。慢 push-in 说亲密。仰角说权力。略 handheld wobble 说真实性 |
| 6 | **用声音作世界建造，非装饰**。合成环境与设计声音纹理建立这是数字世界，这悖论使 avatar 更可信 |
| 7 | **在 prompt 第一句指定 hook**。Seedance 与多数 AI 视频模型对 prompt 开头重量大。**先放 hook 描述** — 0–2s 发生什么 — 任何其他细节前 |
| 8 | **时长决定细节密度**。2-4s 片段：完全聚焦于一刻、一表情、一动作。6-10s 片段：允许一次转场或 beat。15-30s 片段：可描述弧 — 开头、中段、结尾 |
| 9 | **避免"AI-样"描述**。悖论地，描述 avatar 为"AI-generated"或"digital"在 prompt 中常产生视觉陈词滥调 — 蓝格栅、浮动数据、眼睛 lens flares |
| 10 | **用 close-up 规则测试照片级**。写照片级 avatar prompt 时问：这个描述在极 close-up 撑得住吗？如果否 — 如果毛孔、眼睛细节、毛发纹理、微表情 underspecified — 在定稿前 push 那些元素 |

---

## 平台适配

### Seedance 2.0
- 完整镜头词汇 + 角色参考图
- 4-15s，720p
- 用 `@image1` 引用 avatar 参考图（身份一致性）
- 详细灯光 + 微表情描述

### 可灵 1.6
- 中文 prompt
- 5-10s，1080p
- 强调"亚洲人"、"中国场景"如需
- 适合 stylized 3D 风格

### 即梦 3.0
- 极短 prompt
- 5-15s
- 适合 2D animated 风格
- 数字人 IP 抖音生态

### Sora
- 自然语言叙事
- 5-60s 适合完整发布故事
- 后期配音
- 像写剧本

### Veo 2/3
- 物理准确（皮肤、毛发、眼睛）
- 5-8s，4K
- 适合 photorealistic
- 原生音支持

### Runway Gen-3
- 强 motion control
- 4-10s
- 适合 stylized 3D
- 不支持原生音