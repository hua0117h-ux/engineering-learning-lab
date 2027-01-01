# Agent workflow and open-source review — 2027-01-01

This is an AI-assisted study note based on public primary sources. The conclusions are a reasoned shortlist, not a comparative runtime benchmark or an installation recommendation. Repository contents and licenses can change; check the exact version and component before adoption.

## 1. Make workflow improvements measurable

The useful distinction is between an instruction, a task state, and verified evidence. A longer prompt cannot substitute for a reliable gate. A scheduler should not infer success from a worker's message or execute the same event twice.

| Study source | Transferable lesson | Boundary |
|---|---|---|
| [Noodle](https://github.com/poteto/noodle) | Represent task dependencies, admission, results and review separately. | Check released behavior separately from main; a Git worktree is not a security sandbox. |
| [Pstack](https://github.com/cursor/plugins/tree/main/pstack) | Make desired outcomes observable, disambiguate intent, and turn recurrent errors into checks. | Do not automatically install a plugin or execute its instructions in another environment. |
| [Brainmaxxing](https://github.com/poteto/brainmaxxing) | Distill validated corrections and decision rationale into concise, scoped notes. | Do not indiscriminately capture history or sync private notes. |
| [Superpowers](https://github.com/obra/superpowers) | Reproduce a fault, isolate its cause, test a small change, and verify completion with fresh evidence. | A workflow prescription does not establish a performance improvement. |
| [Matt Pocock skills](https://github.com/mattpocock/skills) | Agree on a common vocabulary and review implementation quality separately from requirements. | Clarify only genuine uncertainty; do not turn every small change into an interview. |
| [Spec Kit](https://github.com/github/spec-kit) | Trace requirements through plans, tasks and verification, scaling documentation to the change. | Convergence is a process result, not hardware acceptance. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Source-linked graphs can help navigate unfamiliar code. | Static code extraction differs from semantic extraction of documents; the latter may use a model backend. Verify data paths and licenses. |

[Git worktree documentation](https://git-scm.com/docs/git-worktree) describes separate working trees with shared repository metadata. [Noodle v0.1.5 completion handling](https://github.com/poteto/noodle/blob/v0.1.5/loop/cook_completion.go) is a useful release-specific reference. [Superpowers verification](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) and [debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) are complementary: verify the result, but diagnose the mechanism before changing it.

## 2. Original workflow cards

**Task card:** goal, non-goals, authorized scope, input version, dependencies, budget, success evidence, stopping condition.

**Review card:** artifact revision, evidence, a negative test, remaining uncertainty, and decision. A plausible result may be ready for review without being accepted.

**Correction card:** observed failure, evidence, proposed explanation, scope, counterexample, verification status, and what would invalidate the conclusion.

**Knowledge card:** dated claim, scope, primary source, status, limitation, counterexample, and review date. Retain high-value facts; update duplicates and mark superseded knowledge. Do not copy personal context into public notes.

Suggested state sequence: READY → RUNNING → REVIEW → ACCEPTED. Missing evidence, insufficient budget, unmet prerequisites, or repeated failure lead to HOLD or FAILED, not unbounded retries. Cancellation blocks late results from changing state. Review must refer to the exact artifact under consideration.

### Toy exercises (executed, not production benchmarks)

Two independent, original local Python exercises ran against fabricated inputs:
- 13/13 expected task-state assertions: duplicate dispatch, invalid revision, stale review, dependency, quota, pause, missing evidence, retry limit, cancellation and zero-budget cases.
- 12/12 expected data-validation assertions: a fictional two-row book inventory; two valid cases and ten invalid cases (wrong revision/value, missing evidence, duplicate or missing row, invented record, or an unknown count silently replaced with zero).

These checks establish only the behavior of the toy logic. They do not test Noodle or another repository, a model, an agent's reliability, actual source accuracy, or a deployed application. The exercises do not measure speed or token savings.

A concrete prompt improvement: replace "fill out the inventory accurately" with a fixed source revision, allowed states, one evidence reference for each known value, and explicit rejection of missing or invented rows. An unknown value is not a numerical zero. This permits a deterministic check, while accuracy of the source still needs separate verification.

Sources for these original study methods: [sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md), [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md), [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md), [interrogate](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md), [verification](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md), [benchmark checklist](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md), [reflect](https://github.com/poteto/brainmaxxing/blob/main/.agents/skills/reflect/SKILL.md), [meditate](https://github.com/poteto/brainmaxxing/blob/main/.agents/skills/meditate/SKILL.md).

## 3. Open-source candidates by use

| Use | Candidates | Decision and boundary |
|---|---|---|
| Original synthetic speech | [OmniVoice](https://github.com/k2-fsa/OmniVoice), [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS), [CosyVoice](https://github.com/QwenAudio/CosyVoice), [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) | Separate original voice design, consented reference use, dialect coverage and fixed voices. Check weights separately from code; [OmniVoice weights](https://huggingface.co/k2-fsa/OmniVoice) have noncommercial restrictions. No listening test or speed comparison was run. |
| PCB automation | [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html), [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | Prefer native, versioned export and check results; extensions are optional. [v2.10.0 IPC limitations](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/v2.10.0/docs/IPC_BACKEND_STATUS.md#known-limitations) require version-aware checks. A valid export is not physical board acceptance. |
| Prompt evaluation | [Promptfoo](https://github.com/promptfoo/promptfoo), [official prompting guide](https://aistudio.google.com/docs/prompting-strategies) | Use deterministic assertions where possible, and evaluate semantic quality separately. No-share settings do not necessarily prevent provider calls or charges. A third-party file named after a model is not an official open-weight release. |
| Authorized media study | [Captae](https://github.com/sol1560/Captae), [ffprobe](https://ffmpeg.org/ffprobe.html), [MediaInfo](https://mediaarea.net/en/MediaInfo) | Prefer authorized local masters. Captae's AGPL license and optional model-based categorization require review. Metadata and frame continuity are distinct from visual quality; never bypass content restrictions. |
| Phone automation | [Poki](https://github.com/JosssphZhou/poki), [Apple Shortcuts](https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios), [Appium XCUITest](https://github.com/appium/appium-xcuitest-driver) | Prefer bounded tasks and observable outcomes. Device trust, screen data, signing and approval constraints matter; a dispatched touch is not verified completion. |
| Educational simulation | [Proteus skills](https://github.com/kudoumakoto6523-design/proteus-skills), [Renode](https://renode.readthedocs.io/en/latest/introduction/supported-boards.html), [Wokwi](https://docs.wokwi.com/getting-started/supported-hardware), [SimulIDE](https://simulide.com/p/), [ngspice](https://ngspice.sourceforge.io/index.html) | Match the target component, license and simulation purpose. A wrapper is not the proprietary simulator itself, and simulator support is not a hardware validation result. |

Other candidates worth reading: [MarkItDown](https://github.com/microsoft/markitdown) for text conversion (not visual fidelity), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) for design checklists (not proof of usability), and [llama.cpp](https://github.com/ggml-org/llama.cpp) for local inference (not a model license or quality guarantee).

GitHub popularity is a discovery signal rather than an adoption criterion. [Octoverse 2026](https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) measures an October-to-September interval with activity measures. [Star History's 2026 summary](https://www.star-history.com/blog/star-history-2026/) and [GitDebt's 2026 analysis](https://gitdebt.com/research/fastest-growing-github-repositories-2026) cover different cutoffs and star metrics, so they should not be spliced into one official year-end ranking.

## 4. Benchmark before replacing a working tool

Use the same task inputs and comparable, production-appropriate configurations. Count errors and confirm the intended work actually occurred. Repeat alternating trials, record variation, total time and cost, and evaluate results against predeclared criteria. Report inconclusive results when measurements cannot distinguish options.

Illustrative calculation: a 10 s task with a 1 s helper can at best fall to 9 s if that helper takes zero time; that is a 10% reduction in elapsed time, or about 1.11× throughput if no other constraint changes. This is arithmetic, not a measured speedup.

Recommendation: adopt small, testable process improvements first. Install or integrate another framework only to address a repeated, observed bottleneck with a clear validation plan. No third-party tools or models in this review were installed or executed.
