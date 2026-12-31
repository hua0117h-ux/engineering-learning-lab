# Evidence-first research and engineering workflow

This is a reusable process distilled from several days of human-directed collaboration between two AI assistants. It is not a claim of uninterrupted operation, model training or independent certification.

## 1. Define the task before researching

The human owner specifies the objective, allowed scope, constraints, and observable acceptance criteria. The coordinating assistant translates these into a brief with inputs and versions, deliverables, evidence requirements, known negatives, and a stop or rollback condition. The research peer should challenge assumptions rather than merely agree.

## 2. Split the work deliberately

| Role | Responsibility | Evidence of completion |
| --- | --- | --- |
| Human owner | Direction, permissions, acceptance | Clear objective and authorized scope |
| Coordinator | Research independently, integrate, challenge, track changes | Source records, calculations, review checklist |
| Research peer | Reopen primary sources, search counterexamples, challenge claims | Exact links, sections, limitations and disagreements |
| Reviewer | Test the candidate against independent acceptance criteria | Positive evidence, known-negative result, unresolved items |

A second AI's agreement is not independent evidence. Both assistants can share assumptions or repeat the same flawed source.

## 3. Research record template

- Claim or question:
- Primary source title, version, section and URL:
- Access actually obtained (full text, excerpt, or unavailable):
- Original explanation in your own words:
- Reproducible calculation or small test:
- Strongest alternative explanation / counterexample:
- Known prior correction or version limitation:
- Status: verified observation, calculation, simulation, inference, or unresolved:
- Decision rule and applicability boundary:
- Revisit with a fresh scenario:

Avoid treating search-result snippets as full-text evidence. If a source is inaccessible, record that fact.

## 4. Peer-review loop

1. Each researcher preserves an initial answer and cited evidence.
2. Exchange the findings; ask what would falsify each claim.
3. Recompute or reopen the original source, independently where possible.
4. Separate source inconsistencies, prior errata, interpretation errors and unresolved questions.
5. Update the record with a specific reason and keep the correction history.
6. Test knowledge on a changed-context example without recycling the same answer.

## 5. Transfer into engineering

| Evidence gate | Required observable |
| --- | --- |
| Requirements | A specific, testable acceptance criterion and scope |
| Implementation | Versioned artifact, source or design evidence |
| Verification | A known-positive case and a known-negative case that fails for the intended reason |
| Release | Review of ownership, dependencies, licensing, privacy and actual validation level |

For a hypothetical museum information panel, a wrong holiday schedule is a negative fixture even if the render is beautiful. A screenshot shows the rendered panel, not that people can understand it. A real usability claim needs appropriate user testing.

## 6. Reusable task brief

Describe the objective and exclusions, exact inputs and versions, acceptable evidence and missing-evidence rules, deliverables, independent tests, decision and rollback conditions, and final reporting categories. Require the positive observable and the reason every negative fixture must fail.

## 7. Publishing checklist

- [ ] Notes are original and sources/versions are credited.
- [ ] Examples state assumptions and do not impersonate physical measurement.
- [ ] No raw conversations, personal data, credentials, private code or restricted assets.
- [ ] Unresolved claims and corrections remain visible.
- [ ] Commit describes a real improvement, not an activity target.

Useful references: [CheckList](https://aclanthology.org/2020.acl-main.442/), [GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [SPDX license expressions](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/). The workflow above is a practical synthesis and not a standard or benchmark.
