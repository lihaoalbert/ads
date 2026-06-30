---
name: ad-intake
description: 接收并解析客户材料（视频/PPT/图片/文字 brief），自动生成结构化项目 brief，存到 briefs/{项目}/01-intake.md。在用户说"我有新项目"、"分析这个 PPT"、"看一下这段视频"、"客户给了一份 brief"时触发。
---

# 00 · 客户材料接收与项目立项 (Intake)

## 触发条件
- 用户说"我有新项目"、"新 brief"、"开始一个项目"
- 用户提供视频/PPT/图片/文字 brief
- 用户给客户名 + 材料

## 第一步：识别材料类型

询问或自动识别材料：
- 视频（mp4/mov/avi）→ ffmpeg 抽关键帧
- PPTX（ppt/pptx）→ 解压解析文本
- 图片（jpg/png/webp）→ Read 图像描述
- 文字 brief（md/txt）→ 直接结构化
- 混合 → 全部处理

## 第二步：处理每种材料

### 视频处理
```bash
# 抽 5-10 张关键帧
ffmpeg -i input.mp4 -vf "select='eq(pict_type,I)',scale=720:-1" -vsync vfr -q:v 2 keyframe_%03d.jpg

# 或固定间隔抽帧（每 10% 抽 1 张）
ffmpeg -i input.mp4 -vf "fps=1/2,scale=720:-1" -q:v 2 frame_%03d.jpg
```

用 Read 工具看每张关键帧，提取：
- 视觉调性（颜色、光线、构图、节奏）
- 文字信息（标题、字幕、Slogan）
- 品牌元素（logo、产品、IP 形象）
- 镜头语言（运镜、景别、剪辑节奏）
- 情绪基调

### PPTX 处理
```bash
# 解压 PPTX（本质是 zip）
mkdir -p /tmp/pptx_extract && unzip -o input.pptx -d /tmp/pptx_extract

# 提取所有文本
for slide in /tmp/pptx_extract/ppt/slides/slide*.xml; do
  echo "=== $slide ==="
  # 用 grep 或 python 提取 <a:t> 标签
  python3 -c "
import re
with open('$slide', 'r', encoding='utf-8') as f:
    content = f.read()
texts = re.findall(r'<a:t>([^<]*)</a:t>', content)
for t in texts:
    print(t)
"
done
```

提取信息：
- 项目名 / 品牌名
- 产品名 / 服务名
- 核心卖点（3-5 个）
- 目标受众描述
- Slogan
- 品牌色（如 PPT 中有指定）
- 客户给的视觉参考图描述

### 图片处理
- 用 Read 工具直接看
- 描述风格、色调、构图、品牌元素

### 文字 brief
- 直接结构化

## 第三步：建立项目目录

```bash
PROJECT_DATE=$(date +%Y%m%d)
PROJECT_NAME="<客户名或项目代号>"
PROJECT_DIR="/Users/app/Ads/briefs/${PROJECT_DATE}-${PROJECT_NAME}"

mkdir -p "${PROJECT_DIR}/materials"
# 把客户原文件复制到 materials/（不删除原始位置）
cp -n <客户文件> "${PROJECT_DIR}/materials/"
```

## 第四步：生成结构化 brief

写入 `${PROJECT_DIR}/01-intake.md`：

```markdown
# 项目 Brief · {项目名}

**项目日期**：YYYY-MM-DD
**客户**：{客户名}
**联系人**：{如有}
**项目代号**：{PROJECT_DATE}-{PROJECT_NAME}

## 1. 基础信息

| 字段 | 内容 |
|---|---|
| 品牌名 | |
| 产品/服务 | |
| 行业 | |
| 核心 Slogan | |
| 品牌色 | |
| 品牌调性关键词 | |

## 2. 核心卖点（提取自客户材料）

1. {卖点 1}
2. {卖点 2}
3. {卖点 3}
4. {卖点 4（如有）}
5. {卖点 5（如有）}

## 3. 目标受众（客户描述）

- 年龄：
- 性别：
- 消费力：
- 场景：
- 痛点：

## 4. 客户给的材料清单

| 文件 | 类型 | 关键提取 |
|---|---|---|
| {文件名 1} | 视频/PPT/图片 | {一句话总结} |
| {文件名 2} | ... | ... |

## 5. 视觉调性（从材料分析）

- **整体调性**：
- **主色调**：
- **光线风格**：
- **参考片调性**（如能从材料判断）：
- **客户原话摘录**：

## 6. 客户隐含期待

（从 PPT 排版、图片选择、文字语气推断）
- {期待 1}
- {期待 2}

## 7. 待确认事项

- [ ] 客户没说清的核心问题
- [ ] 需要进一步问的关键决策
- [ ] 客户原话中的歧义

---

**下一步**：进入 01-discovery，与客户做引导式方向确认。
```

## 第五步：建议下一步

向用户展示 intake 总结的关键信息，并建议：
- 进入 01-discovery（如果材料清晰）
- 或先补全 intake（如果材料不全）

例如：
> ✅ 已完成项目立项，brief 存到 `briefs/20260630-{项目}/01-intake.md`。
> 提取了 N 个核心卖点、识别出 M 个视觉调性关键词。
> 建议下一步：进入 `01-discovery` 与客户做引导式方向确认。

## 关键工具
- `Bash`：ffmpeg 抽帧、unzip 解压 PPTX
- `Read`：看图片、读文字 brief
- `Write`：写 brief 文件
- `Bash`：mkdir 建项目目录

## 注意事项
- 客户原文件**不要删除**，只复制到 `materials/`
- 如果材料信息不全，**列出待确认事项**而不是猜测
- 如果 PPT 是中文，保留中文原文
- 如果客户给了多个文件，**先全部看一遍**再开始提取
