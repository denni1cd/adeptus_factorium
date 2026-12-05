# Art Factory V2 workflow evaluation

This handoff distinguishes controlled policy checks from actual production validation. It does not claim the updated factory has improved artwork in a real game.

## Start with a target game

Read `skills/art-investigator/SKILL.md`, `skills/art-factory/SKILL.md`, `skills/art-factory/RENAISSANCE_WORKFLOW.md`, and `skills/art-factory/ART_DIRECTION_TEMPLATE.md`.

Choose a target game and scope the developer has authorized. Record the source revision, actual art/runtime paths, accessible 2D or 3D toolchain, and limits in the target game's `.adeptus_factorium/art/` files. Conservation is the default. Renaissance requires explicit authorization in ART_DIRECTION.md or task scope; once approved, do not request approval for routine creative choices within that scope.

## Controlled workflow tests

Run from the Factorium repository:

```powershell
python -m unittest discover -s tests -v
```

The tests exercise deterministic policy boundaries with controlled inputs. They can establish default mode selection, scope checks, strategy exploration requirements, retry retirement and resume, separate development/release decisions, staging before integration, deferral, baseline comparison, engine neutrality, and evidence/reviewer-record checks. They are not image-generation, visual-quality, target-game, or gameplay tests.

## Production validation

For a real game evaluation:

1. Establish the actual scene or family baseline and runtime dependencies.
2. In authorized Renaissance scope, explore at least three materially different approaches for substantial problems; keep examples reversible.
3. Integrate only useful candidates that pass development acceptance. An imperfect but meaningfully improved candidate may pass; technical, gameplay, performance, direction, evidence, or material-regression failures may not.
4. Evaluate coherent integrated batches against the baseline in scene context. Record both development status and release readiness separately.
5. Preserve stable objective and approach IDs, exhausted attempts, deferred tasks, integrated batches, and next actions so a resumed run continues without replaying failed approaches.
6. Obtain independent adversarial review of coherent batches where available. Reviewers inspect direct source evidence and focus on material defects, production feasibility, and unsupported claims. Do not gate every asset or pause for routine user approval within scope.
7. Report which visual and technical checks were actually performed and whether gameplay was observed. Never claim real artistic improvement from a controlled test or a standalone prototype.

Use `.adeptus_factorium/art/ART_ENVELOPE.md`, `ART_INVENTORY.md`, `ART_DIRECTION.md`, `ART_AUDIT.md`, and `ART_PROGRESS.json`. Keep target-game work in the target repository; do not use this evaluation to rewrite consumer game repositories without authorization.

## Evidence boundary

The helper checks project-relative file existence, recorded hashes and source revision fields, stable workflow state, and review record shape. It rejects evidence labeled as a test fixture and detects stale hashes. It cannot authenticate a relabeled fixture, the truth of a capture's claimed origin, or a reviewer identity. Hashes prove which bytes a record points to, not that those bytes show a genuine game. Independent reviewers must open the linked files themselves; unresolved provenance is reported as unverified. Do not represent a controlled policy test as satisfying production validation.

## Acceptance matrix

| # | Requirement | Controlled check | Production evidence still needed |
| --- | --- | --- | --- |
| 1 | Conservation preserves conservative behavior | default and repair-scope test | real game-specific identity and repair decision |
| 2 | Renaissance permits new creative approaches | authorization and three-approach policy test | actual distinct examples compared with direction |
| 3 | Three failed refinements change strategy or defer | exhaustion test | real attempt history and next strategy/defer record |
| 4 | Imperfect but materially improved art can pass development | non-craft gate test | direct baseline/candidate comparison in target game |
| 5 | Attractive art with technical/gameplay defect is rejected | technical failure test | actual import, runtime, gameplay, and performance checks |
| 6 | Experiments do not replace production prematurely | staging/integration gate test | target repository rollback and integrated diff |
| 7 | A blocked asset does not block unrelated work | defer and integrate test | actual unrelated production change |
| 8 | Scene work uses a baseline and integrated context | baseline policy test | real before/after scene evidence |
| 9 | Development does not imply release readiness | separate release-gate test | project-specific release review |
| 10 | Interrupted work resumes without repeating exhausted approaches | checkpoint round-trip test | actual saved target-game checkpoint resumed later |
| 11 | No particular game, engine, or architecture dependency | generic policy test | verify the target game's actual toolchain |
| 12 | Review cannot rely on fabricated evidence | fixture/hash/reviewer-shape tests; direct evidence rules | genuinely inspected artifacts with supported provenance |

The acceptance matrix is a validation plan and controlled policy result. Only the final column can establish behavior on a real game.
