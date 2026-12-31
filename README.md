# Engineering Learning Lab

> Learn from primary sources. Test the claim. Record what would change our mind.

A growing, AI-assisted engineering notebook curated for an electrical and automation engineering portfolio. These are original summaries and small educational examples, not copied manuals, hardware acceptance reports, or claims of continuous AI training.

## Learning map

| Track | Focus |
| --- | --- |
| Electrical & electronics | Measurement uncertainty, instrumentation, PCB reliability |
| Automation & embedded | State machines, interfaces, timing and reproducibility |
| Software reliability | Service objectives, failure handling and evidence |
| 3D & human factors | Animation time steps, accessibility and visual communication |
| Research & AI evaluation | Source verification, behavioral tests, limitations and corrections |

## First study cards — 2026-12-31

### 01 · Measurement uncertainty
**Rule:** Report the measurand, units, conditions, uncertainty model and coverage factor together; a coverage factor of 2 does not guarantee exactly 95% coverage in every distribution.

**Worked example:** If independent standard uncertainties are 0.10 V and 0.20 V, their combined standard uncertainty is sqrt(0.10² + 0.20²) ≈ 0.224 V. For an explicitly chosen k = 2, expanded uncertainty is about 0.45 V. This is a calculation from stated assumptions, not an instrument measurement. Correlated inputs require covariance terms.

**Source:** [JCGM 100:2008, §7, BIPM publications](https://www.bipm.org/en/committees/jc/jcgm/publications).

### 02 · Embedded and PCB review
**Rule:** An electrical rule check is not evidence that a manufactured board works. Review schematic, footprint, actual assembly and independent acceptance criteria; mark unavailable measurements unknown.

**Example:** A continuity check can verify a connection but cannot alone prove the intended connector pin mapping or the correct component orientation. Record the actual inspected board revision and verification conditions.

**Source:** [KiCad PCB Editor documentation](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html). The review rule is a practical inference, not a claim that a particular board has passed.

### 03 · Software reliability and error budgets
**Rule:** Burn rate is observed error fraction divided by the permitted error fraction; specify the time window and request count before interpreting it.

**Worked example:** With a 99.5% service objective, a 2% observed error fraction uses the budget at 2% / 0.5% = 4 times its steady-state rate. Small sample sizes can produce unstable estimates. An alert is not proof of root cause.

**Source:** [Google SRE Workbook, Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/).

### 04 · Simulation time steps
**Rule:** Separate simulation stepping from display updates.

**Worked example:** An ideal accumulator with a fixed 40 Hz simulation and 60 Hz render cadence averages 2/3 simulation steps per frame (some frames have no full step). Interpolation can smooth presentation; timing and numerical stability still require testing under variable frame durations.

**Source:** [Glenn Fiedler, Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/). This is a new illustrative calculation, not a benchmark.

### 05 · Accessible interfaces
**Rule:** Do not communicate essential status by hue alone. Text or a meaningful shape can supplement color. Distinguish color-as-only-cue requirements from contrast requirements for necessary UI and graphical information.

**Example:** A fault indicator should have a text label or icon, not only red versus green. Relevant web contrast, keyboard and screen-reader behavior deserve separate checks.

**Sources:** W3C WCAG 2.2 Understanding [1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) and [1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast).

### 06 · Behavioral evaluation
**Rule:** Separate a minimum-functionality test, an invariance test and a directional-expectation test. Preserve first answers and choose a new scenario before repeating a test.

**Example:** A scheduling assistant should answer known opening hours, preserve its answer under harmless spelling changes, and change its answer if the schedule changes. One aggregate accuracy score can hide different classes of failure.

**Source:** [Ribeiro et al., CheckList, ACL 2020, Fig. 1 and §2.2](https://aclanthology.org/2020.acl-main.442/). This example is hypothetical, not a model benchmark.

## Evidence and update policy

- Original notes, small reproducible calculations and links to primary sources.
- Record source version/section, observed claim, independent example, limitations and open questions.
- Separate verified source observations, calculations, simulations, interpretations and unknowns.
- Record corrections transparently rather than silently rewriting disagreements.
- Exclude private conversations, personal records, credentials, restricted coursework and unauthorized third-party project files.
- Publish substantive updates when a learning batch has genuinely produced new, checked material. No synthetic activity or inflated validation claims.

## Next milestone

Organize topic-specific notes into versioned files, add small reproducible exercises, and maintain a dated correction log as new learning is reviewed.
