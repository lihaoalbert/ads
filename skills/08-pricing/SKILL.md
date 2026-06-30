---
name: ad-pricing
description: 基于 brief + discovery + 选定概念 + 平台 + 分镜 scope，生成 3 档套餐对比报价单（Essential / Standard / Premium），含分项行项、付款条款、IP 约定、改稿政策。在 03-platform-router 或 05-storyboard 完成后触发。触发词：出报价单、做报价、quote this、算一下多少钱、给个估价。
---

# 08 · 报价单生成 (Pricing & Quote)

## 触发条件

- 用户说"出报价单"、"做报价"、"算一下多少钱"、"quote this"
- 在 03-platform-router（选定概念 + 平台确定后）完成后自动建议
- 在 05-storyboard（分镜范围明确后）完成后自动建议

## 第一步：加载上下文

读取：
- `briefs/{项目}/01-intake.md`
- `briefs/{项目}/02-discovery.md`
- `briefs/{项目}/03-concepts.selected.md`（必读 —— 选定方案）
- `briefs/{项目}/04-platform.md`（必读 —— 平台清单）
- `briefs/{项目}/05-asset-prompts.md`（如已生成，用于计算资产数）
- `briefs/{项目}/06-storyboard.md`（如已生成，用于计算镜头数 + 时长）

读取资源：
- `skills/_shared/pricing-tiers.md`（3 档定义）
- `skills/_shared/compute-rates.md`（AI 工具单价）
- `skills/_shared/service-rates.md`（人工费率）
- `skills/_shared/payment-terms.md`（合同条款模板）
- `skills/_shared/company-info.md`（公司联系信息模版）

## 第二步：计算 scope 量化指标

从上游文档提取（按必需 vs 可选分类）：

### 必需字段
| 字段 | 来源 | 计算 |
|---|---|---|
| `tier` | discovery + selected + platform | 调用 `pricing-tiers.md` 的 `infer_tier()` |
| `main_duration` | storyboard | 主分镜时长（秒） |
| `platform_count` | platform | 派生平台数 |
| `image_count` | asset-prompts | 资产 PNG 数（如已生成） |
| `shot_count` | storyboard | 镜头数（如已生成） |
| `voice_type` | selected/discovery | AI / 真人配音 / 不需要 |
| `music_type` | selected/discovery | 库音乐 / AI原创 / 真人原创 |
| `actor_count` | selected | 真人演员数（0 / 1-2 / 3+） |

### 字段未提供时的处理
- `tier` 未明 → 调用 `infer_tier()` 推断，注明"基于项目复杂度自动推断"
- 其他缺失字段 → 使用默认值（Standard 档中位数），在报价单注明"预估量"

## 第三步：计算 3 档行项成本

按 6 大行项 + 1 PM 行项计算每档：

```python
def compute_tier(tier_name, scope):
    tier_def = pricing_tiers[tier_name]

    lines = {
        'creative':     estimate_creative(scope),       # 创意 / 分镜 / 选品
        'assets':       estimate_assets(scope),         # 静态资产 / KV / 人物
        'video':        estimate_video(scope),          # 视频镜头 × 时长 × 重试
        'audio':        estimate_audio(scope),          # BGM / VO / SFX
        'post':         estimate_post(scope),           # 剪辑 / 字幕 / 封面 / CTA
        'multiplatform': estimate_multiplatform(scope), # 多平台派生
        'pm':           estimate_pm(scope),             # 项目管理
    }
    subtotal = sum(lines.values())
    tax = subtotal * 0.06
    total = subtotal + tax

    # ±10% 区间（给客户谈判空间）
    low = total * 0.92
    high = total * 1.08

    return {
        'lines': lines,
        'subtotal': subtotal,
        'tax': tax,
        'total': total,
        'range': (low, high),
    }
```

### 3.1 创意费（creative）

按 service-rates.md 的角色人天估算：

```python
def estimate_creative(scope):
    days_by_tier = {'Essential': 2, 'Standard': 5, 'Premium': 10}
    rates = {'CD': 1150, 'AD': 800, 'storyboard': 400, 'prompt_eng': 550}
    
    days = days_by_tier[scope['tier']]
    # 假设 CD/AD/storyboard 各占一部分
    return days * 8 * 750  # 平均约 ¥750/小时 → 约 ¥6000/天 × 天数
```

### 3.2 资产费（assets）

按 compute-rates.md 的图像类单价：

```python
def estimate_assets(scope):
    image_count = scope['image_count'] or tier_defaults[scope['tier']]
    unit_cost = 1.0  # GPT Image 2 基准 ¥0.5-1/张
    retry = 1.3
    return image_count * unit_cost * retry
```

### 3.3 视频费（video）

按 compute-rates.md 的视频类单价：

```python
def estimate_video(scope):
    seconds = scope['main_duration'] or tier_defaults[scope['tier']] * 60
    # 加 30% 派生平台时长
    total_seconds = seconds * (1 + 0.3 * max(0, scope['platform_count'] - 1))
    
    unit_per_segment = 22.5  # Seedance 2.0 Pro ¥15-30 中位数
    avg_segment = 6
    retry = 1.7  # 平均 70% 重试
    
    segments = total_seconds / avg_segment
    return segments * unit_per_segment * retry
```

### 3.4 音频费（audio）

按 compute-rates.md 的音频类：

```python
def estimate_audio(scope):
    music_cost = {
        'library': 1500,    # 库音乐
        'ai': 80,            # Suno AI 原创
        'original': 10000,   # 音乐人定制
    }[scope['music_type']]
    
    voice_cost = {
        'none': 0,
        'ai': 100,           # ElevenLabs 90s
        'human': 5000,       # 真人配音 30-90s
    }[scope['voice_type']]
    
    sfx_cost = 500  # 标准 SFX 包
    return music_cost + voice_cost + sfx_cost
```

### 3.5 后期费（post）

按 service-rates.md 的剪辑 + 合成 + 字幕：

```python
def estimate_post(scope):
    days_by_tier = {'Essential': 1.5, 'Standard': 3, 'Premium': 5}
    days = days_by_tier[scope['tier']]
    return days * 8 * 450  # 剪辑师 + 字幕员 + 合成师平均
```

### 3.6 多平台派生费（multiplatform）

按 platform_count - 1 计算（每增加 1 个平台）：

```python
def estimate_multiplatform(scope):
    extra_platforms = max(0, scope['platform_count'] - 1)
    return extra_platforms * 5000 * scope.get('main_duration', 30) / 30
```

### 3.7 PM 费（pm）

按 service-rates.md 的 PM 档：

```python
def estimate_pm(scope):
    days_by_tier = {'Essential': 1, 'Standard': 2, 'Premium': 3}
    return days_by_tier[scope['tier']] * 8 * 300
```

## 第四步：3 档定价表

按 `pricing-tiers.md` 的区间约束最终报价：

| 档位 | Essential | Standard | Premium |
|---|---|---|---|
| 价格区间（万元） | 7-10 | 14-20 | 25-35 |
| 中位数 | 8.5 | 17 | 30 |

```python
def clamp_to_tier(calculated_total, tier):
    """将计算结果拉回档位区间"""
    tier_ranges = {
        'Essential': (7, 10),
        'Standard': (14, 20),
        'Premium': (25, 35),
    }
    low, high = tier_ranges[tier]
    # 计算结果在区间内则保留；偏离则向中位数靠拢
    if calculated_total / 10000 < low:
        return low * 10000
    if calculated_total / 10000 > high:
        return high * 10000
    return calculated_total
```

## 第五步：生成 04-quote.md

输出到 `briefs/{项目}/04-quote.md`：

```markdown
# 报价单 · {项目名}

**报价编号**：QUO-YYYYMMDD-{项目编号}
**报价日期**：YYYY-MM-DD
**有效期至**：YYYY-MM-DD（14 日）
**开票主体**：上海胜因软件技术有限公司
**客户**：{客户名}

---

## 1. 项目范围（一句话）

{项目核心范围摘要 - 从 intake 提取}

**项目周期**：{交付周期}个工作日
**主分镜时长**：{main_duration}秒
**平台数**：{platform_count}个
**资产数**：{image_count}张
**镜头数**：{shot_count}个

---

## 2. 三档套餐对比

| 项 | Essential | **Standard** ⭐推荐 | Premium |
|---|---|---|---|
| **价格区间** | 7-10 万 RMB | 14-20 万 RMB | 25-35 万 RMB |
| 创意方案 | 1 套 | 1 套 | 1 套含策略 |
| 资产数 | ≤ 8 张 | ≤ 15 张 | ≤ 25 张 |
| 主分镜时长 | ≤ 30s | ≤ 60s | ≤ 180s |
| 平台派生 | 1 个 | 3 个 | 5 个 |
| 视频镜头 | ≤ 10 个 | ≤ 30 个 | ≤ 60 个 |
| 真人演员 | 不含 | 1-2 名配角 | 3-5 名 + 主角 |
| 配音 | AI | 真人配音员 | 专业棚录 + 导演 |
| BGM | 库音乐 | 库音乐 + 1 首原创 | 完整原创配乐 |
| 改稿轮数 | 2 轮 | 3 轮 | 5 轮 |
| 交付时间 | 10 工作日 | 20 工作日 | 35 工作日 |
| A/B 变体 | 不含 | 1 套 | 3 套 |
| 投放建议 | 不含 | 简要 | 含数据复盘 |
| 适合谁 | 中小企业首投 | 成熟品牌多平台 | 头部品牌年度 |

---

## 3. 推荐档位：{Standard 档 | Premium 档} 

### 推荐理由

基于项目 scope（{时长}秒 {平台数}平台 {演员}演员 {BGM}BGM），
匹配 {Standard / Premium} 档的核心需求。

### 详细行项 · {推荐档位} 档

| # | 行项 | 内容 | 数量 | 单价 | 小计 |
|---|---|---|---|---|---|
| 1 | 创意概念 | CD + AD 概念设计 | {天}人天 | ¥{x}/天 | ¥{x} |
| 2 | 分镜设计 | 资深分镜师 + 分镜师 | {天}人天 | ¥{x}/天 | ¥{x} |
| 3 | AI 提示词工程 | Prompt Engineer 调优 | {天}人天 | ¥{x}/天 | ¥{x} |
| 4 | 静态资产 | GPT Image 2 资产 | {张}张 | ¥{x}/张 | ¥{x} |
| 5 | 视频生成 | Seedance 2.0 Pro | {秒}秒 | ¥{x}/秒 | ¥{x} |
| 6 | BGM | {库音乐/Suno/原创} | 1 首 | ¥{x}/首 | ¥{x} |
| 7 | 配音 | {AI/真人} | {秒}秒 | ¥{x}/秒 | ¥{x} |
| 8 | 剪辑合成 | 剪辑师 + 合成 | {天}人天 | ¥{x}/天 | ¥{x} |
| 9 | 字幕/封面 | 多平台派生 | {套}套 | ¥{x}/套 | ¥{x} |
| 10 | 项目管理 | PM 全程 | {天}人天 | ¥{x}/天 | ¥{x} |
| | **小计** | | | | **¥{subtotal}** |
| | **增值税 6%** | | | | ¥{tax} |
| | **总计** | | | | **¥{total}** |

### 备选档位 · {其他两档}

#### Essential 档 · ¥{Essential_total}

适合：{短时长单平台首投}

行项同表，差异：
- 创意人天 -{天数}
- 资产 -{张数}
- 视频 -{秒数}
- 平台仅 1 个
- 配音仅 AI

#### Premium 档 · ¥{Premium_total}

适合：{品牌 TVC 多平台}

行项同表，差异：
- 创意人天 +{天数}
- 资产 +{张数}
- 视频 +{秒数}
- 平台 5 个
- BGM 完整原创（¥{x}）
- 真人演员 +¥{x}

---

## 4. 付款条款

| 阶段 | 比例 | 金额 | 时点 |
|---|---|---|---|
| 首付 | 30% | ¥{x} | 签约后 3 工作日内 |
| 中期款 | 40% | ¥{x} | 创意定稿后 3 工作日内 |
| 尾款 | 30% | ¥{x} | 交付验收后 7 工作日内 |

付款方式：对公转账，开票主体"上海胜因软件技术有限公司"，6% 增值税专用发票。

---

## 5. 改稿政策

- 套餐内含 **{revision_rounds}** 轮改稿（每轮 ≤ 5 工作日）
- 超出改稿按 ¥800/小时收取
- 重大方向修改重新计费

---

## 6. IP 与版权

- **尾款付清后**：最终交付物（成片、KV、字幕版本）IP 归客户所有
- **过程文件**（草稿、prompt、AI 中间产物）IP 归胜因所有
- **客户原始素材**：仅用于本项目，不进入 AI 训练集
- **音乐/字体**：含套餐内，商用授权凭证随交付物提供

---

## 7. 适用税率与服务条款

- 适用 **6% 增值税**（服务类）
- 适用**中华人民共和国广告法**及配套法规
- 争议提交**上海仲裁委员会**仲裁
- 合同条款详见《广告片设计制作委托合同》正式版本

---

## 8. 时间线（按推荐档位）

| 阶段 | 第 X 天 | 里程碑 |
|---|---|---|
| D0 | 签约 | 首付到账，启动项目 |
| D1-3 | | 概念确认 + discovery 复核 |
| D4-7 | | 03 概念定稿 |
| D8 | | 中期款到账 |
| D9-15 | | 04-06 分镜 + 资产 |
| D16-22 | | 07 多平台派生 + 内部审片 |
| D23-{N} | | 客户审片 + 改稿 |
| D{...} | | 交付 + 验收 + 尾款 |

---

## 9. 不含项（明确说明）

- 媒体投放预算（抖音/小红书等平台费用）
- KOL/KOC 资源采购
- 第三方素材采购费
- 平台账号代运营
- 法律/合规审查（特殊行业）
- 数据复盘（Premium 含 1 次）

---

## 10. 报价有效期

本报价单有效期至 **{valid_until}**（自报价日起 14 个自然日）。
逾期请联系我方续期或重新出具新报价。

---

## 11. 联系方式与签字

**胜因设计中心**：

- 项目对接：{PM name} · {phone} · {email}
- 客户对接：{AE name} · {phone} · {email}
- 公司地址：上海市{具体地址}

| | 客户 | 胜因 |
|---|---|---|
| 签章 | _____________________ | _____________________ |
| 日期 | _____________________ | _____________________ |
| 联系人 | _____________________ | _____________________ |

---

**报价生成时间**：{ISO timestamp}
**报价单版本**：v1.0
```

## 第六步：填写和优化

- 读完所有上游文档后用 AskUserQuestion 确认关键参数：
  - **预算区间**：如果客户已透露偏好档位 → 直接锁定；未透露 → 让客户选
  - **PM 联系方式**：需要 PM 名字 + 邮箱
  - **公司地址**：标准上海胜因地址

- 如果报价超过客户预期区间 → 在 quote 顶部加 **"调整建议"** 小节，给出降档方案

## 第七步：写入 04-quote.md 并建议下一步

```bash
output_path = briefs/{项目}/04-quote.md
Write(output_path, formatted_quote)
```

然后：

> ✅ 报价单已生成，存到 `briefs/{项目}/04-quote.md`
> 
> **包含**：
> - 3 档套餐对比表
> - 推荐档位详细行项
> - 付款 / 改稿 / IP / 税率条款
> - 签字栏
> 
> **下一步**：
> - 客户审阅 → 选定档位
> - 调整（如需要）→ 重新生成
> - 确认 → 出正式合同

## 关键工具
- `Read`：加载 brief + discovery + selected + platform + asset-prompts + storyboard + company-info
- `Write`：写 `04-quote.md`
- `Bash`（可选）：用 python 脚本精确计算行项 + 校核
- `AskUserQuestion`：让客户确认预算档位 / PM 联系方式

> 公司联系信息（邮箱 / 电话 / 地址）一律引用 `skills/_shared/company-info.md`，**不硬编码**。修改公司信息时只改 `company-info.md` 一个文件即可。

## 注意事项

- **务必先读取所有上游**才能写报价单 —— 缺任一项则跳过该行项的计算
- **3 档对比表必须明确列出差异**（不只是价格，是内容差异）
- **推荐档位用 ⭐ 标识**，并给出推荐理由
- **行项颗粒度要细** —— 不要"视频费用 X 万"这种笼统条目
- **报价有效期 14 天**必须明示
- **不含项明确列出**避免后续争议
- **不含税金额、税额、含税总额**三栏齐备
- **签字栏必须保留**（盖章格式 + 日期栏）

## 经验法则

- Standard 是 80% 项目的默认推荐档
- Premium 只在品牌 TVC / 年度合作时推荐
- Essential 仅在客户预算紧 + 单平台 + 无真人时推荐
- 计算结果偏离 tier 区间超过 20% → 重新审视 scope 字段
- 一份专业的报价单能让客户**立即信任**"这家公司专业"
