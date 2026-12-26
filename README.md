# 基于音频时频特征可视化的节奏游戏自动谱面生成系统

本科毕业论文（设计）项目：以社区节奏游戏 **Phira** 为目标平台，基于 Python 与 librosa 提取音频时频特征并构建多轨可视化中间表示，通过可解释规则将音频事件映射为 Tap / Hold / Flick / Drag 四类音符，生成 RPE `chart.json` 并打包为可导入游玩的 `.pez` 谱面。

## 项目简介

- **目标**：实现从 MP3 音频到 Phira 可游玩 `.pez` 谱面的 Web 自动生成原型系统，使音符类型判定过程可观察、规则可解释、阈值可调节。
- **基线对比**：以 `audio2pez` 默认映射结果为基线，开展客观指标（Type Accuracy、Event F1）与小规模主观试玩对比评估。
- **范围说明**：音频基础分析使用 librosa；基础音符时间点、轨道排布与判定线动效事件复用 `audio2pez` / RPE 模板；本项目重点在**多轨时频可视化中间表示、音符类型可解释映射规则、Streamlit 交互原型及对比评估**。

## 核心内容

1. **音频特征提取与可视化**：提取梅尔频谱、onset 强度、RMS 能量、频谱质心、过零率（ZCR），生成时间轴对齐的多轨特征图。
2. **音符类型可解释映射**：基于能量持续、瞬态高频与 ZCR、密集弱 onset 等条件，设计 Tap / Hold / Flick / Drag 映射规则。
3. **RPE 谱面导出**：生成/修改 `chart.json`，复用判定线事件结构，打包输出 `.pez`。
4. **Web 可视化交互原型**：基于 Streamlit 实现音频上传、特征图展示、阈值调节与谱面导出。
5. **对比评估**：人工标注少量 onset 子集作为真值，对比基线映射与本文规则；结合小规模配对试玩问卷。

## 技术栈

- Python
- librosa / NumPy / SciPy
- Matplotlib
- Streamlit
- RPE / `.pez`（Phira 谱面格式）

## 系统流程

```text
MP3 音频输入
  → librosa 特征提取（梅尔频谱 / onset 强度 / RMS / 频谱质心 / ZCR）
  → 多轨时频特征可视化（中间观察与阈值调参层）
  → 可解释规则映射（Tap / Hold / Flick / Drag）
  → RPE chart.json + 判定线事件
  → 打包 .pez 谱面
  → Streamlit Web 原型 / Phira 导入验证 / 与 audio2pez 基线对比
