---
name: adeptus-factorium-art-factory
description: Improve, replace, or create game art through project-aware Conservation or authorized Renaissance workflows, with verified integration and honest evidence.
---

# Art Factory

## Purpose and mode

Improve the playable game, using the target project's real art systems, toolchain, and developer-owned `.adeptus_factorium/art/ART_DIRECTION.md`. Pair with Art Investigator when the envelope is missing, stale, or insufficient. Findings describe the current game; they do not set the desired style. If ART_DIRECTION.md is absent, use the explicit task scope and default to conservative, reversible changes; ask only when a material decision about direction or protected identity is missing.

Choose **Conservation Mode** by default. Use **Renaissance Mode** only when the developer explicitly authorizes it in the direction or task scope. Authorization covers routine creative choices and production methods inside that scope; do not ask repeatedly. The developer sets the approved identity boundaries; a directive may authorize identity exploration or replacement within its scope. The developer retains authority over lore, gameplay, protected features, and work outside the approved scope. Reference art conveys intent unless exact reproduction is explicitly required.

## Operating rules

- **Conservation:** preserve established identity, fix specific defects, refine existing art, keep families consistent, and avoid unnecessary redesign.
- **Renaissance:** pursue overall game quality. Explore distinct visual directions and production strategies; replace whole families when useful; include composition, environments, materials, lighting, rendering, and gameplay context. A candidate may be rough or temporarily worse than the incumbent while staged.
- In Renaissance Mode, record at least three materially different approaches for a substantial visual problem, with representative evidence and a short explanation of their differences. Seeds, small texture edits, and minor geometry changes are one approach.
- In either mode, after three unsuccessful refinements to an approach, retire it for this production pass. Switch to a different repair strategy within Conservation's identity constraints, or defer it. Keep one stable objective and approach signature in the checkpoint so renaming candidates or work units cannot reset the count.
- In Renaissance Mode, establish a visual baseline, select a coherent scene or family, and prioritize by player impact. Integrate useful work in batches and judge the combined result in context. Deferred work must not block unrelated improvements.
- Stage experiments and preserve rollback. Integrate an imperfect candidate when it materially improves the production game, fits the approved direction, works technically and in gameplay, meets performance needs, has direct visual evidence, and causes no material regression. Do not impose numeric aesthetic scores or reject solely for minor craft issues.
- Keep **development acceptance** separate from **release acceptance**. Development acceptance permits continued production; release readiness still requires the project's higher craftsmanship, consistency, completeness, and release validation. Never imply release readiness from development integration.
- Verify the target's accessible 2D and/or 3D tools and handoffs in this run. Choose any suitable, accessible, verified technique: authored, generated, procedural, modular, licensed third-party, or hybrid. Confirm third-party rights cover the intended project use. Do not claim an untested tool or integration path.
- Where independent review is available, review coherent production batches with adversarial perspectives focused on material visual regressions, technical or gameplay failures, production feasibility, and unsupported completion claims. Reviewers inspect the linked source evidence directly and distinguish defects from acceptable development work. If review is unavailable, record the gap and do not claim independent review passed; continue other safe work. Do not require a review per asset or an extra developer approval inside authorized scope. Escalate only findings that affect protected direction, scope, or material safety.
- Preserve a baseline, evidence links and hashes, source revision, attempts, exhausted approaches, deferred items, integrated batches, review findings, and next action in `.adeptus_factorium/art/ART_AUDIT.md` and `.adeptus_factorium/art/ART_PROGRESS.json` (start from [the progress template](ART_PROGRESS_TEMPLATE.json)). Resume from that checkpoint; do not repeat exhausted work.

## Acceptance and evidence

For Renaissance scene work, compare the same scene against its recorded baseline after integration, using direct visual inspection in the strongest context available. A standalone render cannot establish scene success. Technical checks are project-specific and evidence-based.

Use [Renaissance workflow and policy](RENAISSANCE_WORKFLOW.md) for the acceptance matrix, checkpoint format, batch review, evidence handling, and operating examples. `tools/art_factory_policy.py` checks policy inputs, retry state, development/release separation, scene gates, and evidence/review record consistency; it cannot judge visual merit or authenticate a dishonest observation. Run its controlled tests with `python -m unittest discover -s tests`. Report those as workflow tests, never as game-production validation.

Report what changed, what was integrated, direct visual and technical evidence, release status, what was deferred, and limitations. Use only supported completion claims: visually reviewed, gameplay observed, technical checks only, or needs attention. A workflow test or attractive prototype does not demonstrate real artistic improvement in a game.
