# Renaissance workflow and policy

This resource expands [Art Factory](SKILL.md). The target game's approved Art Direction selects scope and operating mode. If mode is unspecified, use Conservation Mode. A broad visual change in Renaissance Mode is authorized only when the developer authorizes that mode and scope; this approval includes ordinary creative decisions within the scope.

## Select work and capture a baseline

Use Art Investigator's envelope and inventory to select a coherent scene, level, character, environment, or related asset family. Record its source revision, current integrated appearance, runtime entry points, relevant asset dependencies, available tools, and a direct visual baseline. Prefer a representative screenshot or capture in the running game; otherwise capture the actual scene/render path and state its limits. Record a stable objective ID and player-facing reason for prioritizing the work.

Rank candidate work by contribution to player experience: readability and feedback, atmosphere and composition, recognizable identity, visual cohesion, and technical cost as relevant to the actual game. Do not let perfection of one object crowd out higher-impact changes elsewhere.

## Explore a substantial problem

In authorized Renaissance Mode, treat the incumbent as the production baseline, not as a required creative anchor. For a substantial visual problem, make at least three genuinely different approaches. Each should state its visual hypothesis, production strategy, representative example, and why it differs materially from the others. Examples of distinct strategies may include authored painted scenes, modular low-poly construction, or graphic layered silhouettes; three palette tweaks are not three strategies. Conservation Mode does not inherit this exploration requirement.

Explore in reversible staging. Do not reject an experiment only because its first result is less polished than the incumbent. Compare each approach with the approved direction, player experience, and actual technical constraints.

Across both modes, after three unsuccessful refinements, record the failures and retire that approach for the current pass. Use a stable approach signature describing its visual hypothesis and production strategy as the retry key; keep it unchanged across candidate names, seeds, prompts, tool swaps, and nominal work units. Only a materially different strategy starts a new signature, and reviewers should challenge cosmetic relabeling. Resume from the stable objective/signature in `ART_PROGRESS.json`. In Conservation, any changed strategy must still preserve the approved visual identity; otherwise defer it.

Any verified production path is eligible: authored art, generation, procedural construction, modular kits, licensed assets, or combinations. Check tool access, formats, imports, rendering behavior, runtime cost, and rollback in the target project before claiming feasibility. For third-party assets, record a source that permits the intended game use; if rights are unclear, leave the asset unintegrated and mark the path unverified. Support 2D and 3D according to verified project capabilities; no engine or architecture is assumed.

## Development and release gates

### Development integration

Accept an imperfect candidate for development when all are true:

1. Direct comparison shows meaningful improvement over the current production baseline.
2. It fits the approved direction and scope.
3. Required import, rendering, dependency, and integration checks pass.
4. Gameplay still works and performance is acceptable for the project.
5. Reviewers can inspect the actual candidate and relevant in-game or scene evidence.
6. No material visual, technical, gameplay, or performance regression remains.

Artistic craft can remain unfinished if it does not prevent useful integration. Development acceptance is a progress decision; it does not claim the work is release-ready. Do not invent a numeric aesthetic score, count adjectives or keywords, or reject minor imperfections as automatic failures.

### Release readiness

Evaluate release readiness separately against the game's actual release needs: craftsmanship, visual consistency across the affected scope, completeness of coordinated variants, release validation, and any project-specific requirements. The release bar may be substantially higher. Record both statuses separately.

## Integrate and evaluate the scene

Preserve the incumbent and relevant configuration until an accepted candidate is ready to integrate. Integrate a coherent batch where practical, then review the combined result in the same scene/context as the baseline. Check the strongest available gameplay view, scale, camera, composition, lighting, material response, effects, and interface interaction relevant to the work. Project-specific tests may establish gameplay functionality without a live gameplay capture. When the running game is unavailable, inspect actual renderer/scene output, mark gameplay as unobserved, and do not claim that in-game appearance was verified.

If an asset remains blocked after its strategy is exhausted, defer it with a reason and next useful condition. Continue safe improvements to the environment, lighting, neighboring assets, or other work units. Track integrated batches as progress; generated-file counts, iterations, reviews, and documentation volume are not progress measures.

## Independent batch review

For each coherent production batch involving substantive changes, request two separate adversarial perspectives when independent review is available: one on technical/gameplay integrity and regressions, the other on visual direction, player-context impact, feasibility, and the truth of completion claims. Batch minor Conservation repairs together. Both inspect the same immutable evidence packet and can disagree. Include actual changed assets, baseline and integrated captures, source revision, checks, and limitations. Ask reviewers to identify material defects; do not fail a development batch for polish that belongs at release.

Keep reviewer findings in the audit. Resolve material blockers or state the deferred work. These are bounded batch reviews, not asset-by-asset approval gates; do not interrupt authorized routine production for developer approval. If the execution environment cannot provide independent review, report the gap accurately and do not represent self-review as independent.

## Durable checkpoint

Maintain `ART_PROGRESS.json` beside `ART_AUDIT.md` using [the progress template](ART_PROGRESS_TEMPLATE.json). Keep objective IDs stable across candidate and nominal work-unit renames. The helper stores one stable attempt lineage per objective and supports a shared source revision. Suggested shape:

```json
{
  "schema_version": 1,
  "requested_mode": "renaissance",
  "renaissance_authorized": true,
  "source_revision": "<target-game revision>",
  "objectives": {
    "scene:harbor:readability": {
      "baseline_evidence": [{"path": "<project-relative path>", "sha256": "<digest>"}],
      "unsuccessful_refinements": {"painted volumes | brush materials | low-angle composition": 3, "modular silhouettes | 3D blockout | rim lighting": 1},
      "retired_approaches": ["painted volumes | brush materials | low-angle composition"],
      "deferred_work_units": ["dock-signage"],
      "integrated_batches": ["lighting-and-ground-materials"],
      "approach_notes": {"painted volumes | brush materials | low-angle composition": "three failed refinements; change strategy"},
      "next_action": "evaluate the integrated harbor capture against baseline"
    }
  }
}
```

The included Python checkpoint helper serializes counts, baseline evidence pointers, integrated work, and continuation state. The pointer entries need only contain project-relative path and hash; store the full origin, capture method, source revision, visual comparison, failure rationale, reviewer findings, and direct observations in `ART_AUDIT.md`. Projects may retain equivalent machine-readable state in their own format; stable IDs, attempt history, and truthful continuation notes are required regardless of format.

## Evidence integrity and limits

Link exact project-relative artifacts and record their hashes and source revisions. Reviewers must open the linked files themselves and compare the actual baseline, candidate, and integrated output. Reject missing or stale links, hash mismatches, records labeled as test fixtures, unsupported tool claims, and assertions with no artifact or check behind them. Keep controlled fixtures clearly labeled as tests.

File hashes prove which bytes were reviewed, not that an image is a truthful game capture or that a reviewer was honest. No local workflow validator can cryptographically prove a visual judgment. Direct inspection, provenance records, and genuinely separate reviewers reduce that risk; if provenance cannot be established, mark the claim unverified. Never let this limitation turn a controlled test into a claim of real production success.

## Conservation compatibility

Conservation retains Art Factory's conservative purpose: keep established visual identity, repair specific defects, refine existing work, and avoid unnecessary redesign. New identities, asset-family overhauls, or materially different treatments require explicitly authorized Renaissance scope. The selected mode applies to the approved project scope recorded in `ART_DIRECTION.md` and in the matching `ART_PROGRESS.json` checkpoint.
