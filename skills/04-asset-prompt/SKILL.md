---
name: ad-asset-prompt
description: 基于选定方案和平台，列出本项目所需视觉资产清单（产品 hero、KV 风格图、场景、人物、道具），每个资产生成 MJ/Flux/SD 即用 prompt。在 03-platform-router 完成后触发。
---

# 04 · 视觉资产 Prompt 生成 (Asset Prompt)

## 触发条件
- 03-platform-router 完成后
- 用户说"先生成几张产品图"、"做 KV"、"资产 prompt"

## 第一步：加载上下文

读取：
- `briefs/{项目}/selected.md`（调性、关键词、情绪板）
- `briefs/{项目}/04-platform.md`（主分镜规格）
- `skills/_shared/brand-tropes.md`（参考）
- `skills/_shared/lighting-vocabulary.md`（灯光词）

## 第二步：列出资产清单

```markdown
## 本项目视觉资产清单

### 1. 产品类
- [ ] **Asset #1 · 产品 hero shot** — 用于主 KV / 分镜 #1 起始帧
- [ ] **Asset #2 · 产品特写** — 用于分镜关键揭示镜头
- [ ] **Asset #3 · 产品 360° 帧** — 用于分镜旋转镜头
- [ ] **Asset #4 · 产品使用场景** — 用于分镜生活化场景

### 2. KV 风格图
- [ ] **Asset #5 · 主 KV 风格** — 用于主视觉海报/视频首帧
- [ ] **Asset #6 · 副 KV 备选** — 用于派生版本

### 3. 场景环境
- [ ] **Asset #7 · 场景 A** — 主场景
- [ ] **Asset #8 · 场景 B** — 副场景

### 4. 人物（如需）
- [ ] **Asset #9 · 主角形象** — 主角参考
- [ ] **Asset #10 · 配角/群演** — 背景人物

### 5. 道具/元素
- [ ] **Asset #11 · 关键道具** — 如产品包装/礼物/工具

### 6. 风格参考帧
- [ ] **Asset #12 · 风格参考 A** — 调性参考
- [ ] **Asset #13 · 风格参考 B** — 调性参考
```

**实际项目中挑 5-10 个最关键的资产**生成 prompt，不要全做。

## 第三步：每个资产生成 prompt（MJ/Flux/SD 三平台）

### Midjourney v6.1 格式

```markdown
### Asset #1 · 产品 hero shot
**用途**：主 KV / 分镜 #1 起始帧
**构图**：center frame, low angle
**光线**：single key light from upper left
**景别**：medium shot
**风格**：{调性关键词}

**Midjourney v6.1 prompt**:
```
A premium black ceramic water bottle on a polished obsidian surface,
studio product shot, soft gradient background from charcoal to
obsidian, single key light from upper left casting long shadow,
subtle fill from right, water droplets on surface catching rim
light, hyperrealistic, 8k, --ar 16:9 --style raw --v 6.1
```

**Negative prompt**:
```
--no blur, distortion, text, watermark, low quality, deformed, ugly
```
```

### Flux 1.1 Pro 格式

```markdown
**Flux 1.1 Pro prompt**:
```
A premium black ceramic water bottle on a polished obsidian surface.
Studio product shot. Soft gradient background from charcoal to
obsidian. Single key light from upper left casting long shadow.
Subtle fill from right. Water droplets on surface catching rim
light. Hyperrealistic, 8k, photographic quality.
```
```

### Stable Diffusion XL 格式

```markdown
**Stable Diffusion XL prompt**:
```
(premium black ceramic water bottle:1.3), (polished obsidian
surface:1.2), (studio product shot:1.4), (soft gradient
background:1.2), (charcoal to obsidian:1.0), (single key light
from upper left:1.3), (long shadow:1.0), (water droplets:1.2),
(rim light:1.1), (hyperrealistic:1.4), (8k:1.3), (photographic
quality:1.3), (centered composition:1.2), (low angle:1.0)

Negative: blurry, distorted, text, watermark, low quality,
deformed, ugly, extra fingers, extra limbs
```
```

## 第四步：写入 asset-prompts.md

`briefs/{项目}/05-asset-prompts.md`：

```markdown
# 视觉资产 Prompt · {项目名}

**项目**：{项目名}
**日期**：YYYY-MM-DD
**资产总数**：{N} 个

## 资产清单

| 编号 | 名称 | 用途 | 关键规格 | 状态 |
|---|---|---|---|---|
| #1 | 产品 hero shot | 主 KV | 16:9, 低角度 | ✅ prompt |
| #2 | ... | ... | ... | ... |

---

## Asset #1 · 产品 hero shot

**用途**：主 KV / 分镜 #1 起始帧
**构图**：center frame, low angle, 30° tilt
**光线**：key light upper left, fill right, rim back
**景别**：medium shot (产品占画面 60%)
**调性**：`premium, minimalist, refined, sophisticated`
**色温**：3200K 暖
**参考**：Apple product shots, 蒂芙尼 jewelry close-up

### Midjourney v6.1
```
{完整 prompt}
```

### Flux 1.1 Pro
```
{完整 prompt}
```

### Stable Diffusion XL
```
{完整 prompt}
```

---

## Asset #2 · ...

{重复结构}

---

## 资产使用建议

- **分镜引用**：在 05-storyboard 中用 `@asset-1` 形式引用
- **变体策略**：每个核心资产建议生成 3-5 个变体供选择
- **后期调整**：生成的图可能需要修图、调色，资产 prompt 只是起点
- **避免重做**：先小批量测试 1-2 个，确认调性对了再批量生成

---

**下一步**：进入 05-storyboard，基于这些资产生成完整分镜。
```

## 第五步：建议下一步

> ✅ 视觉资产 prompt 已生成，共 {N} 个核心资产
> 存到 `briefs/{项目}/05-asset-prompts.md`
> 建议先用 1-2 个 prompt 在 MJ 测试调性，确认后再批量生成
> 下一步：进入 `05-storyboard` 生成完整分镜

## 关键工具
- `Read`：加载 selected + platform + brand-tropes + lighting
- `Write`：写 asset-prompts

## 注意事项
- **不要堆砌形容词**，要写具体可执行的 prompt
- 关键参数（构图、光线、景别、调性）写在 prompt 头部
- MJ 用 `--ar` `--style` `--v` 参数
- Flux 用自然语言，物理准确
- SDXL 用 `(keyword:1.3)` 权重
- 调性关键词要**与 selected.md 一致**，不要飘
- 同一个资产在 3 个平台要写**3 个版本**，不是翻译
- 先小批量测试调性，**别一次生成 20 个发现全偏了**
