# Evidence-first AI short-film prototyping

A transferable workflow note, 2027-01-02. This is a method for original productions, not a recipe for guaranteed virality.

## 1. Screen references without overstating evidence

Record the platform, original source URL, capture time, length and visible metrics. A sampled playback range supports a claim about that range, not continuous viewing or audio. A small comment sample can inspire hypotheses, not establish an entire audience's preferences. Missing metrics are unknown, not zero.

For every observation, label it **observed**, **sample**, **inferred**, **fictional design**, or **unverified**. Separate narrative observations, practical hypotheses and original production instructions. Never include private notes, viewer identifiers, copyrighted source media or actual recordings in the public workflow.

## 2. Design something worth telling before choosing a model

Write a one-line protagonist's goal, a competing obligation, an irreversible consequence or trade-off, and what each secondary character wants. The point of a scene is a visible action or decision, not a slogan or emotional adjective. The opening should establish the promise; the ending should reveal what changed and what remains difficult.

For a fictional example: a character needs to return a borrowed book before a bus leaves. The librarian has a different goal: keep a damaged book out of circulation until repaired. The story develops from their choices, not from a random change in facial expression.

## 3. Build a small testable shot

Use a shot card with:
- Purpose and incoming state.
- One principal action (cause, action, reaction).
- Identity, clothing, spatial layout, prop and direction locks.
- Shot scale, motivated camera movement, light and sound cue.
- What may vary and what must not change.
- Observable pass/fail conditions (grip, contact and occlusion, expression timing, screen direction, identity, readable action).

A longer prompt is not necessarily better. Try one shot with a controlled change, record its actual tool/inputs, and inspect comparable timestamps. A text A/B is a hypothesis, not an experiment on a video model.

## 4. Preview timing before expensive generation

Make an actual editable time line and a small dynamic previsualization using available native tools. In an original pilot, a deterministic 2D rig was rendered at 540×960 and 24 fps. This proved encoding and some motion timing, not photorealism or temporal consistency of a generative model. Preserve separate visual-design reference stills, the animation rig, rendered files and verification notes.

Check the frame count against the timeline, run complete decode, then inspect actual decoded frames at hold, action and reaction intervals. Automated pixel differences indicate motion but cannot judge acting, narrative or correct contact by themselves.

## 5. Review before scale-up

Use at least three independent dimensions: narrative comprehension (goal and choice), physical/visual integrity (identity and contact), and operational feasibility (license, cost, hardware, supported controls). Treat critical errors as blockers, not averaged-away cosmetic defects. Record unavailable measurements and independent review boundaries explicitly.

Use official source materials and platform-published documentation for factual details. Check license and actual local compatibility before installing heavy generation stacks; a claimed VRAM minimum is not verified runtime on your hardware.

## 6. After user approval, assess public results

Predefine an engagement target and comparable cohort; visible likes, shares and comments are not the same as views or completion. Compare publication age and content format; report what cannot be observed. Practice results and self-ratings cannot establish a viral hit.

## References
- [FramePack official project](https://github.com/lllyasviel/FramePack)
- [LTX-Video official project](https://github.com/Lightricks/LTX-Video)
- [Wan2.2 official project](https://github.com/Wan-Video/Wan2.2)
- [FFmpeg documentation](https://ffmpeg.org/documentation.html)

Model projects above are candidates to investigate, not recommendations established by testing. This note describes an actually exercised native preview method and limits, not completed benchmark results of those video models.
