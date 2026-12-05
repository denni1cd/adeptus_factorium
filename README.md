# Adeptus Factorium

Adeptus Factorium is a growing library of **factory-based skills** for solving recurring problems in software repositories. Each factory provides a project-aware workflow for investigating, improving, creating, or validating a particular kind of repository work.

Game dialogue and game art are the first domains represented here. They demonstrate the approach; they do not limit what the repository can cover. Future factories can address other repository concerns when a repeatable, evidence-led workflow adds value.

## What is a factory-based skill?

A factory-based skill is a reusable workflow for one class of repository problem. It first learns how the target project actually works, then carries out focused work in traceable batches, checks the result against project-specific evidence and the user's stated goals, and records enough progress for future runs to continue reliably.

The full definition and design criteria are in [Factory-based skills](docs/FACTORY_BASED_SKILLS.md).

## Current factory catalog

| Factory | Repository work | Skills |
| --- | --- | --- |
| **Dialogue Factory** | Audit and conservatively repair authored or generated game dialogue for character, context, knowledge, and routing fit. | [Dialogue Investigator](skills/dialogue-investigator/SKILL.md), [Dialogue Factory](skills/dialogue-factory/SKILL.md) |
| **Art Factory** | Investigate and improve game art in default Conservation Mode or explicitly authorized Renaissance Mode, with scene-level production and evidence-backed integration. | [Adeptus Factorium Art Investigator](skills/art-investigator/SKILL.md), [Adeptus Factorium Art Factory](skills/art-factory/SKILL.md) |

These pairs are the initial examples. A future factory may combine investigation and execution in one skill when the work does not benefit from a separate discovery stage.

## Shared working principles

- **Learn the repository before acting.** Use its implementation, data, documentation, dependencies, and available tools as evidence. Do not assume a universal layout or workflow.
- **Keep findings separate from goals.** Record project facts and uncertainties separately from user-controlled direction, constraints, and approvals.
- **Work in bounded batches.** Review a useful unit, make only changes supported by evidence, and keep progress durable so long runs can resume.
- **Preserve sound work.** Repair the actual defect and leave unaffected code, content, or assets alone.
- **Verify the result honestly.** Use checks that fit the output, distinguish checks performed from checks unavailable, and report unresolved risks or blockers.

## Current modules

### Dialogue Factory — V0.1

Dialogue Investigator maps the game's dialogue systems, character knowledge, state, triggers, voice evidence, and relevant generation paths. It records a game-specific Dialogue Envelope and source Inventory. Dialogue Factory uses that map to review reachable contexts and chooses whether to leave a line unchanged, fix its routing, provide a needed variant, or rewrite defective content.

Typical target-game artifacts live under `.adeptus_factorium/dialogue/`: `DIALOGUE_ENVELOPE.md`, `DIALOGUE_INVENTORY.md`, `DIALOGUE_DIRECTION.md`, and `FACTORY_AUDIT.md`.

### Art Factory — V2 workflow

Art Investigator maps 2D/3D sources, gameplay context, dependencies, integration requirements, and tools verified in the current environment. Art Factory defaults to conservative repairs for established visual identities; explicitly authorized Renaissance work explores materially different strategies and prioritizes integrated scene-level improvement.

Development acceptance is distinct from release readiness. Local attempt checkpoints retire a strategy after three unsuccessful refinements, preserve deferred work, and support resume. Independent adversarial review focuses on coherent batches. See [the Renaissance workflow](skills/art-factory/RENAISSANCE_WORKFLOW.md), [the controlled and production evaluation handoff](docs/WORK_ART_FACTORY_HANDOFF.md), and [the prior stagnation review](docs/ART_FACTORY_STAGNATION_REVIEW.md). The Factorium policy tests do not establish that the workflow has improved artwork in a real game.

For Codex installation and activation without collisions with a generic `art-factory` skill, use the unique identifiers `$adeptus-factorium-art-investigator` and `$adeptus-factorium-art-factory`. Follow the [Art Factory Codex setup guide](skills/art-factory/README.md), and verify the active skill IDs and target-game checkpoint before production work.

Typical target-game artifacts live under `.adeptus_factorium/art/`: `ART_ENVELOPE.md`, `ART_INVENTORY.md`, `ART_DIRECTION.md`, and `ART_AUDIT.md`.

## Repository structure

```text
adeptus_factorium/
├── LICENSE
├── README.md
├── docs/
│   ├── ART_FACTORY_STAGNATION_REVIEW.md
│   ├── FACTORY_BASED_SKILLS.md
│   └── WORK_ART_FACTORY_HANDOFF.md
├── tests/
│   └── test_art_factory_policy.py
├── tools/
│   └── art_factory_policy.py
└── skills/
    ├── art-factory/
    │   ├── RENAISSANCE_WORKFLOW.md
    │   ├── ART_DIRECTION_TEMPLATE.md
    │   ├── ART_PROGRESS_TEMPLATE.json
    │   └── SKILL.md
    ├── art-investigator/
    │   └── SKILL.md
    ├── dialogue-factory/
    │   └── SKILL.md
    └── dialogue-investigator/
        └── SKILL.md
```
