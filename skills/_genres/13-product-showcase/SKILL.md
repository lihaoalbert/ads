---
name: ad-product-showcase
description: 生成产品展示与 KV 动态化视频 prompt。适用于主图视频、详情页头图、落地页首屏、旗舰店 banner、产品 hero shot、360° 旋转、特写微距、KV 拆层动效、材质展示、动态光影、爆炸图。触发词：product showcase、product hero、KV、key visual、main image、product video、360 spin、macro shot、product detail、product page、landing page hero、产品展示、主图视频、详情页头图、KV 动态化、产品 hero。
---

# Product Showcase · 产品展示与 KV 动态化 Prompt

> 让电商主图、产品页头图、落地页首屏活起来。高端产品片的产品工程师手册。

## 平台与输入规格

- **图像**：最多 9 张（产品多角度、材质特写、使用场景、品牌 KV）
- **视频**：最多 3 段（产品演示、爆炸图、动画参考）
- **音频**：最多 3 段（电子 BGM、SFX、旁白）
- **输出**：5-15s（主图视频标准长度）
- **主投比例**：1:1（淘宝主图）/ 16:9（落地页头图）/ 9:16（小红书/抖音）/ 9:9 / 1:1 通用

---

## 6 种产品展示模式

### 1. Hero Shot 静止

**适用**：高端产品、奢侈品、美妆、3C
**时长**：3-5s（短到极致）
**调性**：纯净、悬浮、灯光雕塑

```
0-2s: 黑屏 / 纯色背景淡入
2-4s: 产品从黑/背景中浮现，灯光勾边
4-5s: 静帧 hold 1s
```

### 2. 360° 旋转

**适用**：3C、珠宝、腕表、小型产品
**时长**：5-10s
**调性**：沉浸、节奏、细节全展示

```
0-1s: 产品正面静态
1-7s: 360° 慢速旋转（30°/s 速度）
7-9s: 回到正面 + 关键细节特写
9-10s: 静帧 hold
```

### 3. KV 拆层动效

**适用**：KV 衍生、二次元设计、IP 衍生
**时长**：5-8s
**调性**：平面感、z 轴层次、动效

```
0-1s: KV 完整画面
1-3s: 前景元素先动（粒子、烟雾、光效）
3-5s: 中景元素再动（人物、产品）
5-7s: 背景元素最后（远景、纹理）
7-8s: 全部元素到达位置，hold
```

### 4. 材质特写微距

**适用**：美妆、护肤、奢侈品、面料
**时长**：3-6s
**调性**：质感、ASMR、细节

```
0-1s: 整体产品
1-4s: 镜头快速推进到材质微距
4-6s: 表面特写（光在表面运动、纹理、液体）
6s: hold
```

### 5. 动态光影

**适用**：设计感产品、艺术化 KV
**时长**：5-8s
**调性**：戏剧、光雕塑、神秘

```
0-1s: 产品静态
1-5s: 灯光运动（绕产品打光、扫光、渐变）
5-7s: 灯光固定在最佳角度
7-8s: hold
```

### 6. 爆炸图 / 拆解

**适用**：3C 数码、汽车、机械、家电
**时长**：8-12s
**调性**：科技、精密、说明性

```
0-2s: 完整产品
2-6s: 各部件按顺序向外飞散（保留 3D 关系）
6-8s: 各部件 hold 显示细节
8-10s: 重新组装
10-12s: 完整 hold
```

---

## 5 种产品背景

### 纯色 / 极简
- 纯黑（高端电子、男士香水）
- 纯白（美妆、护肤）
- 品牌色（强化品牌识别）
- **适合**：hero shot、KV、产品主图

### 场景
- 桌面（文具、3C 配件）
- 卫浴（个护、家居）
- 户外（运动、户外用品）
- **适合**：场景化产品、使用场景

### 抽象
- 渐变背景
- 几何体
- 粒子场
- **适合**：设计感产品、IP 衍生

### 自然
- 草地、沙滩、岩石
- 树叶、水面、木材
- **适合**：自然系产品、有机品牌

### 城市
- 街景、建筑、天台
- 霓虹、雨夜
- **适合**：时尚、潮牌、城市生活

---

## 6 种产品展示镜头

### Slow Push-In · 慢推进
```
Camera slowly pushes in from [wide/medium] to [close-up] over [duration] seconds.
Speed: [0.2x-0.5x] normal. Constant speed. Subject remains in frame ratio.
Background compresses with distance. Effect: intimacy and importance.
```

### Slow Orbit · 慢环绕
```
Camera orbits [subject] at [angle] per second. Distance: constant.
Slight tilt up/down to reveal [top/side/bottom]. Total orbit: [90°/180°/360°] in
[duration] seconds. Smooth, no jitter.
```

### Macro Push · 微距推进
```
Camera begins at standard framing of [subject detail area]. Slowly pushes to extreme
macro. At macro, focus is razor-sharp on [specific texture/material]. Shallow DOF.
Surface reflections and textures become the primary subject.
```

### Crane Reveal · 升降揭示
```
Camera begins at low angle looking up at [product]. Slowly rises. As it rises, the
full [product/environment] reveals. End position: [eye level/overhead]. Smooth, no shake.
```

### Slide Across · 横移
```
Camera slides horizontally across [product surface/space]. Continuous motion. New
details reveal as camera passes. Used for elongated products or to show surface details.
```

### Pull-Back Reveal · 拉远揭示
```
Camera begins tight on [specific detail]. Slowly pulls back. Subject shrinks in frame
as [environment/setting] reveals around it. Total pull-back: [8-12] seconds. The reveal
builds the context.
```

---

## 6 种产品展示灯光

### Wrap Soft · 包裹柔光（最常用）
- 大 softbox / 大窗
- 4800-5500K
- 柔和包裹
- **适合**：美妆、护肤、家居

### Single Hard · 单硬光
- 单点硬光
- 3200K
- 戏剧性 shadow
- **适合**：香水、珠宝、腕表

### High-Key · 高调
- 多 soft source
- 5500K
- 几乎无 shadow
- **适合**：消费电子、白色家电

### Rim Light · 边光
- 强 rim from behind
- 任何色温
- 主体从背景分离
- **适合**：轮廓感强、剪影产品

### Practical · 场景内光
- 来自画面内的灯、窗、屏幕
- 3200-5500K 混合
- **适合**：场景化产品

### Rim + Key · 双灯
- 边光 + 强 key
- 一冷一暖
- **适合**：高端产品 hero shot

---

## KV 拆层动效详解

### z 轴拆层原理
KV 拆层动效把静态平面设计变立体动效，关键是**保留视觉关系 + 分层依次动**。

### 拆层步骤

1. **分析原 KV**：识别前景、中景、背景元素
2. **定 z 轴深度**：给每个元素分配深度值（前景 z=+1、中景 z=0、背景 z=-1）
3. **分运动阶段**：
   - 阶段 1（0-2s）：背景元素轻微动（云、光、远景）
   - 阶段 2（2-4s）：中景元素出现（人物、产品）
   - 阶段 3（4-6s）：前景元素激活（粒子、烟雾、字体）
   - 阶段 4（6-8s）：所有元素到达位置，hold

### 拆层 prompt 模板

```
SEEDANCE 2.0 PROMPT — KV LAYERED ANIMATION, 8 SECONDS, 1:1

Background layer (0-2s): [color gradient/cloud/sky/abstract texture] drifts slowly. Subtle
parallax. Cool 6000K ambient. Sound: low ambient drone.

Mid layer (2-4s): [product/character/hero element] fades in from center, slight scale-up
from 0.95 to 1.0 with ease-out. Slight forward z movement (closer to camera). Lighting
activates: [key light from upper-left, 4800K]. Sound: soft impact 同步 reveal.

Foreground layer (4-6s): [particles/light rays/bokeh/sparkles] materialize. Z depth
closer than mid layer. Floating motion, slow rotation. Color: [warm/cool/accent]. Sound:
chime 同步 first particle, then sustained sparkle ambient.

Final composition (6-8s): All layers settle. Composition reads as the original KV but
with depth and life. Hold 2 seconds for thumbnail. Sound: final chord, decay to silence.
```

---

## 360° 旋转详解

### 速度选择
| 产品 | 转速 | 时长 |
|---|---|---|
| 小型（腕表、珠宝） | 30°/s | 12s 一圈 |
| 中型（耳机、化妆品） | 45°/s | 8s 一圈 |
| 大型（家电、家具） | 60°/s | 6s 一圈 |
| 超大（汽车） | 90°/s | 4s 一圈 |

### 旋转 prompt 模板

```
SEEDANCE 2.0 PROMPT — 360° SPIN, 8 SECONDS, 1:1

Camera: orbits [subject] at constant [45°/s] speed. Distance: 60cm equivalent. Height:
[eye level/30° above]. Smooth gimbal motion, no shake.

Background: [solid color/gradient/environment] stays static, providing contrast.

Lighting: [key light + rim light] follows subject as it rotates — light position is fixed
in world space, subject moves through it. Different facets catch light at different
moments.

Subject: [product material/texture/color]. Centered throughout rotation. No movement of
subject itself (only via camera orbit).

Focus: [shallow DOF f/2.0 for hero/portrait feel] OR [sharp focus for technical detail].
Both work for different moods.

Sound: [steady electronic beat matching rotation rhythm] OR [single ambient drone] OR
[no music, only product SFX].
```

---

## 材质微距展示

### 拍摄什么
- **金属**：拉丝、镜面、磨砂、阳极氧化
- **玻璃**：透明、磨砂、镀膜、液体
- **塑料**：高光、磨砂、纹理、镶嵌
- **皮革**：纹路、缝线、染色、压花
- **织物**：经纬、提花、印花、复合
- **食品**：液体倾倒、颗粒、糖霜、蒸汽

### 微距 prompt 模板

```
SEEDANCE 2.0 PROMPT — MATERIAL MACRO, 5 SECONDS, 1:1

Camera: extreme close-up on [material/surface]. Shallow DOF f/1.4. Focus plane is razor-
sharp on [specific detail — stitching/veining/grain/pore].

Motion: [raking light passing across surface / camera slow push-in / object slowly turning].
Speed: 0.2x normal. Reveals [depth/texture/pattern].

Lighting: raking sidelight from [left/right] 45°. Hard light source, creates micro-shadows
in every texture detail. Background: dark, out of focus.

Color: [natural material color] with [highlight color] catching edges. Slight saturation
boost on [specific feature — gold thread / wood grain / liquid highlight].

Sound: [ASMR texture sound — leather/silk/water/glass]. No music.
```

---

## 完整示例 Prompt

### 示例 1：高端腕表 hero shot（5s, 1:1）

```
SEEDANCE 2.0 PROMPT — WATCH HERO, 5 SECONDS, 1:1

0-1s: Black screen. Hold 0.5s. Subtle dust particles drift in low ambient light.

1-4s: Slow push-in toward mechanical watch resting on polished black marble. Speed 0.2x
normal. Watch occupies lower center third. Vast dark space above and around. Single hard
key light from upper-left 45°, casting defined clean shadow to lower right. Watch face
catches light; bezel glints with single specular highlight.

4-5s: Hold on watch. Camera arrives at 40cm equivalent. Background: deep black, no texture.
Surface: black marble with fine veining, slight reflection of watch visible.

Lighting: single-source drama, main light 5500K, rim light 3200K catching case edge.

Color grade: cream highlight roll, deep warm shadow, metallic accent preservation — gold
indices fully saturated, all other tones desaturated 75%.

No motion blur. No depth of field effect — watch in full sharp focus front to back. No
camera shake. No text.

Sound: silence first 2s. At 2s: single soft mechanical tick. Tick repeats every 1s. No
music. The silence IS the luxury.

Aspect ratio: 1:1 (product main image). Duration: 5 seconds.
```

### 示例 2：护肤品 360° 旋转（8s, 1:1）

```
SEEDANCE 2.0 PROMPT — 360° SPIN, 8 SECONDS, 1:1

0-1s: Serum bottle static, white infinity cove background, center frame, medium shot.

1-7s: Camera orbits bottle at 45°/s, completing 360° rotation. Distance constant 50cm.
Height: eye level. Smooth gimbal. Bottle stays centered.

Lighting: large softbox camera-left 4800K wrap. Rim light from behind-right 6500K. As
bottle rotates, glass facets catch and release highlights. Liquid inside bottle (amber
color) shifts visibility depending on angle.

Focus: shallow DOF f/2.0. Bottle face sharp. Background soft bokeh.

Background: pure white infinity cove, no shadow, no visible floor line. Only the bottle
exists.

Color grade: clean, slight warm push on amber liquid, slight cool on glass. Natural.

Sound: minimal electronic 90 BPM, four-on-the-floor kick, low volume. Ambient: subtle
glass facet "chink" on each 90° rotation.

Aspect ratio: 1:1 (Taobao main image). Duration: 8s.
```

### 示例 3：3C 耳机爆炸图（10s, 1:1）

```
SEEDANCE 2.0 PROMPT — EXPLODED VIEW, 10 SECONDS, 1:1

0-2s: Premium black wireless earbuds with charging case, white studio background, soft
wrap light, camera static. Subject: complete product.

2-3s: Subtle scale-up to 1.05x. Hold 1s. Hint at deconstruction.

3-6s: Earbud components fly outward from center, maintaining 3D spatial relationship.
Sequence:
- Charging case lid opens upward and floats up
- Earbuds separate and float out
- Internal components (driver, battery, chip) reveal in exploded arrangement
- All parts hover in fixed positions, slowly rotating individually
Camera: static wide to capture all parts. Sound: precise mechanical "click" on each
separation, building in intensity.

6-8s: Hold on exploded view. All parts labeled (subtle annotation lines extending to
callout labels in small sans serif). Sound: ambient electronic sustains.

8-10s: Components reassemble in reverse order. Each part clicks back into place. Camera
static. Sound: reassembly clicks in reverse, ending with final magnetic "thunk" of case
close. Hold 0.5s on complete product.

Color: matte black with subtle warm metallic accents on internal parts. White background.
Clean tech aesthetic.

Aspect ratio: 1:1. Duration: 10s.
```

### 示例 4：KV 拆层动效（8s, 1:1）

```
SEEDANCE 2.0 PROMPT — KV LAYERED ANIMATION, 8 SECONDS, 1:1

INPUT: @material[image1] — original KV design (e.g., brand key visual)

Background layer (0-2s): KV background (gradient sky, geometric pattern, abstract) drifts
slowly. Subtle parallax. Slight desaturation, cool 6500K. Sound: low ambient drone.

Mid layer (2-4s): KV hero element (product, character) materializes from center. Slight
scale from 0.95 to 1.0 with ease-out. Slight forward z-movement. Lighting activates: key
from upper-left 4800K. Sound: soft "reveal" impact 同步.

Foreground (4-6s): KV foreground elements (light rays, particles, brand text, floating
objects) appear. Closer to camera than mid layer. Floating motion, slow rotation.
Brand color: warm accent. Sound: chime 同步 first particle, sustained sparkle ambient.

Final composition (6-8s): All layers settle. Composition reads as original KV but with
3D depth and life. Hold 2 seconds for thumbnail. Sound: final chord, decay to silence.

Color: matches original KV palette. Movement: subtle, not chaotic. Mood: original KV mood
+ life.

Aspect ratio: 1:1 (Taobao main image / Xiaohongshu / landing page). Duration: 8s.
```

---

## 产品展示硬规则

| # | 规则 |
|---|---|
| 1 | **产品永远在画面中心**（除非刻意偏构图） |
| 2 | **焦点永远在产品上**（背景可以模糊） |
| 3 | **不超 3 个运动元素**（产品 + 1 个元素 + 灯光） |
| 4 | **背景不能抢戏**（永远是产品第一） |
| 5 | **不堆砌镜头运动**（一个产品展示只用一种运动） |
| 6 | **5 秒内必出产品**（hero shot 1-2s 必出） |
| 7 | **配色不超过 3 种**（产品色 + 背景色 + 1 强调色） |
| 8 | **灯光始终服务产品**（不炫技） |
| 9 | **声音不超过 2 层**（BGM + SFX，不加 VO） |
| 10 | **结尾必 hold 1-2s**（给 thumbnail / 静态图时间） |

---

## 平台适配

### Seedance 2.0
- 完整 5-15s 单 prompt
- 详细灯光 + 镜头运动
- 用 `@image1` 引用产品原图
- 4-15s 输出，720p

### 可灵 1.6
- 中文 prompt
- 5-10s
- 适合产品旋转 + 材质展示
- 强调"高级感"、"产品细节"

### 即梦 3.0
- 极短 prompt
- 5-15s
- 适合 KV 拆层动效
- 9:16 / 1:1 兼容好

### Sora
- 自然语言
- 5-60s 适合完整产品演示
- 后期配音
- 像写剧本

### Veo 2/3
- **最适合产品 hero**。物理准确（金属反光、玻璃折射、液体）
- 5-8s，4K
- 适合 hero shot、材质微距
- 原生音支持

### Runway Gen-3
- 强 motion control
- 4-10s
- 适合爆炸图、KV 拆层
- 不支持原生音