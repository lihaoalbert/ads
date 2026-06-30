# AI 视频生成平台对照 · Platform Comparison

> 选对平台 = 减少 50% 的返工。

## 一、平台速查表

| 平台 | 时长 | 分辨率 | 原生音频 | 中文支持 | prompt 风格 | 优势 | 弱项 | 适用场景 |
|---|---|---|---|---|---|---|---|---|
| **Seedance 2.0** (Higgsfield) | 4-15s | 720p | ✅ | 中 | 极丰富镜头词汇 | 镜头控制最精确 | 短 | 强控制短片、复杂运镜 |
| **可灵 1.6** (Kling) | 5-10s | 1080p | ✅ | 优 | 中文友好 + 运镜词 | 国产、人物真实 | 创意空间有限 | 抖音短片、人物 |
| **即梦 3.0** (Jimeng) | 5-15s | 1080p | ✅ | 优 | 短、场景化 | 字节系、抖音生态 | 调性偏单一 | 抖音、电商 |
| **Sora** (OpenAI) | 5-60s | 1080p | ❌ | 中 | 自然语言、叙事 | 电影感、长镜头 | 不可控、需配音 | 概念片、电影感 |
| **Veo 2/3** (Google) | 5-8s | 4K | ✅ | 中 | 自然语言、物理 | 质量最高、物理准确 | 短 | 高端产品、概念片 |
| **Runway Gen-3 Alpha** | 4-10s | 1080p | ❌ | 中 | 强 motion control | 精确运镜、可控 | 短、需配音 | 艺术片、视觉实验 |
| **Pika 2.0** | 3-10s | 1080p | ✅ | 弱 | 短 prompt | 快速、易用 | 短、控制弱 | 社媒、测试 |
| **Luma Dream Machine** | 5s | 1080p | ❌ | 弱 | 自然语言 | 快速、便宜 | 短、质量一般 | 概念验证 |
| **Midjourney Video** | 5-10s | 1080p | ❌ | 弱 | 视觉化 prompt | 视觉风格强 | 不可控 | 艺术、视觉特效 |

## 二、各平台详细 prompt 风格

### Seedance 2.0 / Higgsfield
- **最佳 prompt 风格**：超长、专业、精确
- **示例**：
```
A young woman stands in a sunlit minimalist loft, golden hour light
streaming through floor-to-ceiling windows, dust particles visible
in volumetric light, slow dolly in from medium shot to close-up on
her face, f/1.4 shallow depth of field with bokeh background, warm
color grading 3200K, soft key light from upper left, fill light
from camera right, sound: ambient room tone with subtle sub-bass
swell building to impact at 3.0s.
```
- **关键技巧**：
  - 用完整英文术语
  - 时间码精确到 0.1 秒
  - 同时描述视觉和声音
  - 引用资产用 `@image1`, `@video1`, `@audio1`
  - 最长支持约 200 词

### 可灵 1.6 (Kling)
- **最佳 prompt 风格**：中文 + 关键英文术语
- **示例**：
```
一位亚洲女性站在阳光充足的极简公寓中，golden hour 光线从落地窗
洒入，空气中可见微尘的体积光，slow dolly in 从 medium shot 推进到
面部 close-up，f/1.4 浅景深，背景虚化 bokeh，暖色调 3200K，左上
方柔和 key light，右侧 fill light，ambient room tone 环境音伴随
sub-bass swell 在 3 秒处达到 impact。
```
- **关键技巧**：
  - 镜头词保留英文（"dolly in", "close-up"）
  - 调性词保留中文
  - 强调"亚洲人"、"中国场景"等本地化元素
  - 控制在 150 字内

### 即梦 3.0 (Jimeng)
- **最佳 prompt 风格**：极短、场景化、动作明确
- **示例**：
```
阳光充足的极简公寓，一位亚洲女性站立，golden hour 暖光从落地窗
洒入。镜头从 medium shot 缓慢推进到 close-up，浅景深。
```
- **关键技巧**：
  - 越短越好（<80 字）
  - 不堆砌运镜词
  - 强调动作和场景
  - 抖音生态最顺

### Sora (OpenAI)
- **最佳 prompt 风格**：自然语言、叙事、电影感
- **示例**：
```
A cinematic tracking shot follows a young woman through a sunlit
minimalist loft at golden hour. The camera slowly pushes in from a
medium shot to an intimate close-up, as if drawn to a secret she
is about to share. The air is thick with floating dust particles
backlit by warm light. Everything moves at the pace of memory.
```
- **关键技巧**：
  - 像写电影剧本一样写 prompt
  - 强调情绪、节奏、隐喻
  - 避免堆砌技术词汇
  - 后期需要自己配音频

### Veo 2/3 (Google)
- **最佳 prompt 风格**：自然语言 + 物理准确描述
- **示例**：
```
A young woman standing in a minimalist loft at golden hour. The
camera is mounted on a slow dolly, smoothly pushing in over 4
seconds from a medium shot to a close-up. Warm sunlight from a
window on the left casts a soft key light. Dust particles are
visible in the air. The footage should feel cinematic and slow,
like a memory unfolding. The woman maintains eye contact with the
camera.
```
- **关键技巧**：
  - 描述物理（光线、阴影、反射、碰撞）
  - 明确相机位置和运动
  - 强调"should feel like..."的氛围
  - 物理音（碰撞、流水）原生支持

### Runway Gen-3 Alpha
- **最佳 prompt 风格**：精确 motion control
- **示例**：
```
A young woman in a sunlit minimalist loft, golden hour light, slow
dolly in from medium shot to close-up, f/1.4 shallow depth of field.
Camera motion: dolly forward at 0.5 meters/second for 4 seconds.
Lighting: warm key light from upper left, soft fill.
```
- **关键技巧**：
  - 明确指定 motion 速度
  - 镜头控制最精确
  - 不支持原生音频
  - 短 prompt（<100 词）效果更好

## 三、平台语法差异对照

| 语法 | Seedance 2.0 | 可灵 | 即梦 | Sora | Veo | Runway |
|---|---|---|---|---|---|---|
| 资产引用 | `@image1`, `@video1`, `@audio1` | 平台上传 | 平台上传 | 平台上传 | 平台上传 | 平台上传 |
| 时长单位 | 秒 | 秒 | 秒 | 秒 | 秒 | 秒 |
| 比例参数 | `--ar 16:9` | 内置 | 内置 | 内置 | 内置 | 内置 |
| 风格参数 | `--style raw` | 内置 | 内置 | 不支持 | 不支持 | 不支持 |
| 负面词 | `--no blur` | 平台字段 | 平台字段 | 不支持 | 平台字段 | 平台字段 |
| 时间码 | ✅ 0.1s 精度 | 段落描述 | 段落描述 | 段落描述 | 段落描述 | 段落描述 |

## 四、平台选型决策树

```
需要复杂运镜 / 镜头控制？
├── 是 → Seedance 2.0 / Runway
└── 否
    ├── 需要长镜头（>15s）？
    │   ├── 是 → Sora
    │   └── 否
    │       ├── 需要 4K 高质量？
    │       │   ├── 是 → Veo
    │       │   └── 否
    │       │       ├── 主要投放在国内（抖音/小红书）？
    │       │       │   ├── 是 → 可灵 / 即梦
    │       │       │   └── 否 → Seedance 2.0
    │       │       └── 需要物理真实（碰撞/水/火）？
    │       │           ├── 是 → Veo
    │       │           └── 否 → Seedance 2.0
```

## 五、负面词清单（避免生成元素）

通用负面词（适用于 Seedance / Runway）：
- `--no blur, distortion, text, watermark, signature, deformed, ugly, low quality`
- `--no extra fingers, extra limbs, deformed hands, mutated`
- `--no overexposed, underexposed, low contrast`
- `--no anime, cartoon, illustration` （写实片要排除动漫）
- `--no static image, still frame` （避免生成静态图）

## 六、prompt 模板转换示例

### 同一条 prompt 在 3 个平台的写法

**核心创意**：金色时刻，一个亚洲女性站在极简公寓里，镜头从 medium shot 慢推到 close-up，浅景深，暖色调。

**Seedance 2.0 prompt（详细）**：
```
Young Asian woman standing in a minimalist white loft at golden hour,
floor-to-ceiling windows on the left, dust particles visible in
volumetric warm light, slow dolly in from medium shot to close-up
over 4 seconds, f/1.4 shallow depth of field with bokeh background,
warm color grading 3200K, soft key light from upper left, fill light
from camera right, sound: ambient room tone with subtle sub-bass
swell building to impact at 3.0s.
```

**可灵 prompt（中文为主）**：
```
一位亚洲女性站在极简白色公寓中，golden hour 时刻，落地窗在左侧，
空气中有微尘在体积光中飘动。slow dolly in 从 medium shot 慢推到
close-up，4 秒完成，f/1.4 浅景深，背景 bokeh 虚化，暖色调 3200K，
左侧 key light，右侧 fill light。环境音 ambient room tone，sub-bass
swell 在 3 秒处到 impact。
```

**即梦 prompt（极短）**：
```
极简公寓，golden hour 暖光，一位亚洲女性站立。慢推镜头，medium shot
到 close-up，浅景深。
```

**Sora prompt（电影感自然语言）**：
```
A cinematic tracking shot follows a young Asian woman in a minimalist
white loft bathed in golden hour light. The camera drifts toward her
slowly, as if drawn to a quiet revelation. Sunlight pours through
floor-to-ceiling windows, catching dust in the air. Everything moves
at the pace of memory.
```

## 七、混用策略

对于 30s+ 的长片，**不要指望一个平台一次生成**。推荐：

1. **主分镜用 Seedance 2.0 / 可灵**：控制力强，5-15s 一段
2. **长镜头用 Sora**：5-60s 一次过，但精度低
3. **关键揭示用 Veo**：物理感强，4K 高质量
4. **后期拼接**：在剪辑软件中拼接、加 SFX、配音
5. **混用模板**：每个镜头选最适合的平台
