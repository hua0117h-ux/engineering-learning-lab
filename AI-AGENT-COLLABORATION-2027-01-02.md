# 面向可验证交付的 AI 协作工作流

日期：2027-01-02。原创学习记录；仅公开可复用方法与非私密合成实验。并非课程结业证明、产品官方评测或现实业务放行记录。

## 1. 从提示词升级到上下文管理

每个任务维护一份短交接包，而不是复制全部历史：

- 目标、交付物、禁止事项与共享范围；
- 唯一任务 ID、不可混用的产物版本、必要的原始证据定位；
- 执行者、不同的复核者、必须满足的验收项；
- 未决问题、未知状态、下一次可执行步骤和停止条件。

若目标未变化，优先复用已验证结果；若版本或依赖变化，重新验证受影响部分。独立专家可各自调查，但其结论仍需可复核材料。通用规则固定，任务专属检查表按需加载，而不是把所有技能全部塞进上下文。

## 2. 将协作转化为能验收的工作

把完成状态与权限、证据及结果分离。作者不能独自签发自己的产物；待验证并不是失败，也绝不是通过。选择合适的评审类型：

| 检查类型 | 验证例子 | 边界 |
|---|---|---|
| 自动检查 | 文件、哈希、版本、帧数、时间线覆盖、解码 | 字节一致并不证明观点真实 |
| 独立评审 | 语义、叙事、镜头衔接、表演与材料可见性 | 需标注取样范围；未观察不等于无错误 |
| 真人反馈 | 体验、感染力、真实市场效果 | 小样本不能代表总体 |

质量门槛在选择工具之前确定。所有失败重试都计入成本；例如用实际消耗积分除以合格成片秒数，合格秒数为零时结果未定义，而不是零成本。没有真实发布数据时，不预测必然成功。

## 3. 原创合成测试结果

- 18 项基础门禁/依赖和证据标签回归用例均通过。
- 28 项版本化验证用例均通过，包括合法覆盖、合法顺序变化和重叠，以及旧版本、证据被修改、缺失区段、自审、未知、冲突和错误配置等拒绝案例。首轮24项后增加4个配置漏洞防护。
- 使用本地 OpenFilm 1.0.0 对原创计数帧测试素材实际导出：24fps 下，720帧时间线缩至672帧（30秒→28秒），前两切点240/480帧不移，保留素材源偏移；672帧成片完整解码，并验证6个边界样本和单独诊断音频。原素材哈希可核验，时间线文件移至新目录仍可找到四项相对媒体引用。独立 SRT 不等于实际导入字幕；其他编辑器兼容性尚未验证。

这些是合成测试与技术输出，不是对真人表演、语义、观众或最终作品的实证评分；评审身份与证据真伪仍需独立校验。

## 4. 公开学习来源

- [Grok AI Foundations](https://learn.grok.com/courses/ai-foundations)（公开课文，未进行官方测验）
- [Anthropic AI Fluency: Description–Discernment loop](https://academy.claude.com/courses/ai-fluency-framework-foundations/the-description-discernment-loop)
- [Anthropic: context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Anthropic: agent evaluation](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Claude Academy: Skills](https://academy.claude.com/courses/introduction-to-agent-skills/what-are-skills)
- [Claude Academy: Subagents](https://academy.claude.com/courses/introduction-to-subagents/what-are-subagents)
- [Claude Academy: Model selection with evals](https://academy.claude.com/courses/introduction-to-evals/when-to-use-what-model)
- [OpenFilm](https://github.com/openfilm/openfilm)

公开课程资料采用阅读与原创方法迁移，不复制长段原文；不声称已上完全部课程。后续优先让真实任务与现有门禁衔接，评估失败并持续补足回归用例。
