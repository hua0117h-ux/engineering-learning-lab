# 多模态 AI 工程选型与验收：从模型卡到可复核交付

2027-01-02 | 公开学习笔记，独立合成测试，不含项目素材、个人数据或第三方作品。

## 1. 先做资源与许可筛选

Hugging Face 的热度只作为发现入口；核对作者、上游模型、权重版本、格式与实际文件体积。模型参数或磁盘大小并不等于峰值显存；gated 与许可是两个不同问题。不要把作者在特定硬件下的基准套到自己机器。

| 分类 | 优先研究 | 为什么及限制 |
|---|---|---|
| 多语字幕 | [faster-whisper-small](https://huggingface.co/Systran/faster-whisper-small)、[SenseVoiceSmall](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | 前者为 MIT 转换模型，约484 MB；后者为特殊模型许可，约936 MB。需要统一文本、重叠对白、尾部静音和时间轴实测。 |
| 英语流式识别 | [Moonshine Streaming Tiny](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | MIT，约176 MB；要测首个有效 token、稳定文本与中断，不能仅凭标称 streaming。 |
| 双工语音 | [Moshi](https://github.com/kyutai-labs/moshi) | 同时听说架构值得研究；模型权重与显存预算大于普通 TTS，暂不视作低显存设备首选。 |
| 镜头辅助验收 | [SAM2.1 Tiny](https://huggingface.co/facebook/sam2.1-hiera-tiny)、[Depth Anything V2 Small](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) | Apache-2.0，分别约156 MB、99 MB 的 safetensors；分割与相对深度是辅助证据，不证明真实身份、绝对尺寸或接触。 |
| 生成 | [Wan 2.2](https://github.com/Wan-Video/Wan2.2)、[TRELLIS.2](https://huggingface.co/microsoft/TRELLIS.2-4B) | 先看官方显存需求再决定是否量化或卸载。生成网格不是可直接动画、制造的工程模型。 |
| 评估 | [UTMOSv2](https://github.com/sarulab-speech/UTMOSv2) | 预测MOS可筛查异常，不能替代盲听，更不能等同于声音身份相似。 |

以上是原始文档选型，未做这一批模型的推理测试。许可、版本和资源需在实际安装前再次检查。[Model Cards](https://huggingface.co/docs/hub/model-cards) / [模型文件安全说明](https://huggingface.co/docs/hub/security-pickle)。

## 2. 审查提示词：把主观目标变成可观察条件

- 语音：固定原始文本、参考声线和设置；明确语义引发的停顿、声音渐变；分析识别错误、音量削波、时长和盲听，而不是要求泛泛地“更自然”。
- 视频：固定角色与道具、镜头和情绪动机；例如发现朋友 → 眼神定向 → 微笑 → 招手 → 放松。一个镜头只承担一个主要事件。逐帧检查是否真的发生、顺序是否合理；遮挡处不把看不见的接触当成功。
- Agent：明确输入、许可输出、保存路径范围、结果与可验证条件。示例为读取原始 JSON，计算 6×7，另存结果，确认原始哈希不变、重载有效、数值正确。
- 在可控条件下比较弱提示词与结构化提示词。若生成器不能精确控制帧时序，分镜而不是用更多控制词假装能做到。输出需包含 PASS、FAIL、REVIEW（需复核）及 N/O（不可观察）。

## 3. 真实运行的合成回归练习

**连续性门槛**：12个合成正负例均得到预期判定（相机与物体位移分离、合理移动、突跳、遮挡、丢失观察、尺寸变化、身份变化、切镜等）。没有真实素材上的召回率或准确率结论。

**提示词验收结构**：音频、视频、Agent各6例，18/18预期一致；已检查缺失数据和负例不能误判成功。它验证的是判据代码，不是提示词生成质量。必须通过实际录音、图像或文件获取指标，不能让模型随意自报。

## 4. 后期工具实测

- [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) v0.18.1，Apache-2.0：在隔离环境写入三段各240帧的24fps时间线；仅将C尾部减48帧。真实重载验证 A[0,240)、B[240,480)、C[480,672)，总长28秒；原始素材范围及沉默、字幕、事件标记保持预期。音视频以 MissingReference 表示，因此未验证播放、审美或编辑器兼容。
- [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) v0.7.4，BSD-3-Clause：原创144帧、24fps、320×180静音测试片，真切点48、96，闪光26。默认 Content 和 Adaptive 均得到26、48、96（2真1假）；Content 最小长度30帧只得到96（漏1）；Adaptive 最小长度30帧得到48、96（2真0假0漏）。只在此合成片成立，不将阈值推广到真实快切、叠化或运动。
- [WhisperX](https://github.com/m-bain/whisperx) 保留作长对白时间对齐候选；[Promptfoo](https://github.com/promptfoo/promptfoo) 借鉴回归评估思想。两者本轮未部署、未运行模型。

## 5. 落地顺序

1. 锁定分镜、原始文件和可观察的交付标准；保留版本与哈希。
2. 低成本的离线验收先行；代价大的生成只重做失败镜头。
3. 对视觉连续性、遮挡、运动与对白时间轴采集独立证据，分开技术合格与艺术评价。
4. OTIO 保持剪辑数据、标记与原始素材可追溯；PySceneDetect 只产生候选切点，实际剪辑由导演复核。
5. 保留模型卡、实际运行日志、反例、最终判定；对真实素材下一步做同输入盲审和多轮对照。

核心结论：**工具会运行、测试通过、作品好看，是三种不同的证据。** 任何未经实际验证的能力都不能当成成果。
