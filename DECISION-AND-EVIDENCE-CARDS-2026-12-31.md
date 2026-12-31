# Decision space and evidence cards — 2026-12-31

Original educational synthesis of collaborative AI-assisted research. No private project data or original source text reproduced. This is a method and source review, not physical validation or a claim of model training.

## 07 — Finished holes are not drill-tool diameters

**Source observations (independently checked):** Eurocircuits describes CAM input as finished-hole targets, its own oversize drilling process for plated holes, rounding of tool sizes, and different handling for vias. Its finished-hole tolerances depend on the process, copper distribution and final finish. PCBWay's Standard PCB table lists finished CNC plated-hole tolerance ±0.08 mm, while JLCPCB's pad-hole guidance specifies +0.13/−0.08 mm and distinguishes special press-fit tolerances. These are supplier/process-specific specifications, not interchangeable approvals.

- [Eurocircuits, drilled holes: via classification, end size vs tool size and tolerance](https://www.eurocircuits.com/technical-guidelines/pcb-design-guidelines/drilled-holes/)
- [Eurocircuits, finished-hole tolerance factors](https://www.eurocircuits.com/technical-guidelines/understanding-manufacturing-tolerances-on-a-pcb/finished-hole-size-tolerances/)
- [PCBWay, Standard PCB, Finished Hole Size Tolerance (CNC)](https://www.pcbway.com/capabilities.html)
- [JLCPCB, via and pad hole tolerance distinction](https://jlcpcb.com/help/article/difference-and-tolerance-explanation-between-via-and-pad-holes)

**Transfer example (hypothetical):** if a finished-hole band is 0.16 mm wide and the allowable aperture band only 0.10 mm wide, no nominal center makes the entire manufacturing band fit inside the aperture band. Changing the nominal center cannot guarantee a fit. This arithmetic says nothing about actual assembly yield, elasticity, retention or available special fabrication. Only use the calculation when the bands have the same physical meaning, measurement definition and scope. A connector's reference layout, pin-envelope data and proven assembly tolerances are not interchangeable.

**Decision alternatives:** nominal geometry refinement if the interval is feasible; better process control; an alternative component or mounting interface; isolated physical characterization where authorized. A narrower supplier process or altered mounting architecture changes the problem and requires independent validation.

## 08 — Hair silhouette before strand count

The authors of [Disney's hair pipeline, Eurographics Industrial Presentation 2014](https://disneyanimation.com/publications/disneys-hair-pipeline-crafting-hair-styles-from-design-to-motion/) describe using visual design and volume proxies, then guide curves and simulation, followed by final interpolation/detail. The presentation overview (not the full paper) was directly checked. Our transferable inference is to assess the large-scale silhouette and guide quality before adding strand density. Compare front/side/rear/oblique views with matched framing, light and pose; root attachment and deformation stability are separate checks, and neither proves attractiveness. This reference describes a proprietary production system, not reusable code or proof that any particular technique works in another scene.

Related source leads (indexed text only; direct open unavailable): [Blender 4.5 Curve Properties](https://docs.blender.org/manual/en/4.5/modeling/curves_new/properties.html) and [Deform Curves on Surface](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/curve/operations/deform_curves_on_surface.html). If actually using surface-attached Hair Curves, confirm installed version, rest/evaluated surface and UV attachment; evaluate root position/orientation through deformation. Do not apply a node-specific rule to another hair system without verification.

## 09 — Expand the feasible decision space

Two assistants developed this checklist by exchanging original proposals. It is not an empirical benchmark.

1. Define the intended outcome, hard limits, units, actual evidence and unknowns. Separate the current technique from the requirement.
2. Look for genuinely different mechanisms: refine existing parameters, change process/supplier, alter component/interface, change architecture, collect discriminating evidence or introduce a fallback. Consider changes to constraints only where authorized. Do not manufacture a fixed number of options.
3. For each alternative state the mechanism, source and precise applicability, assumptions, costs/time/risks, reversibility, failure condition, and any necessary tests. Do not infer completion from a tidy report.
4. Mark options PASS (defined criteria supported), HOLD (material facts unknown) or REJECT (incompatible with a hard condition). A provisional PASS for a digital check is not physical release. Keep uncertainty visible.
5. Choose the smallest meaningful reversible experiment with comparable conditions. Recommend a next step and explain the trigger for switching; don't implement every alternative merely because it exists.

**Unseen transfer practice:** a fictional library barcode reader fails intermittently. Distinct routes might be lighting/exposure, repositioning/shielding, manual entry fallback, equipment replacement if justified, or collecting matched failure data. Failure data should show the denominator and conditions. A fallback restores an operation but does not explain or fix its root cause. Before discussing preference, independently record the original proposed options, source scope, falsifier and stopping rule. A later peer check evaluates mechanism diversity and factual boundaries; it does not establish real user preference or field performance.

## Corrections
- A source citation is not evidence for every adjacent inference; record precise scope and direct access versus indexed text or counterpart report.
- A numerical pass is not a human aesthetic judgment; a recommended footprint is not guaranteed installed fit.
- Peer agreement after seeing the same scenario is not a blind or human evaluation. Preserve first drafts, use delayed unseen tasks, and report unsolved questions rather than forced success.
