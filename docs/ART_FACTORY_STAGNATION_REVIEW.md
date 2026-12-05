# Art Factory stagnation review (historical V1 record)

This record documents the preceding V1 recovery change and remains historical evidence. The operating policy was subsequently replaced by [Art Factory V2](../skills/art-factory/SKILL.md) and its [Renaissance workflow](../skills/art-factory/RENAISSANCE_WORKFLOW.md); V2 is authoritative for current behavior.

**Case:** AF-ART-2026-11-30-01  
**Base:** `ec02aa2530de31ef3476548c683a0942f8c08641`  
**Status:** Implementation review passed; PR #2 remains open. No executable test ran, so the caller's conditional merge gate is not met.

## Objective and evidence

Assess whether Art Factory should better detect artistic stagnation, preserve the user's visual objective, and recover without adding project-specific rules.

The caller supplied a narrative of repeated below-reference artwork during Star Strider production. The Factorium checkout contains no Star Strider assets, candidate images, approved direction, rejection history, prompts, run traces, or project `ART_AUDIT.md`. The narrative is therefore recorded as caller-reported evidence; its details and cause could not be independently verified here.

Repository evidence is the Art Factory skill at the base commit. It already requires user-approved Art Direction, real representative examples, visual review, attempt limits, a circuit breaker for recurring degradation after an approved approach, and an audit of failures.

## Diagnosis

The reported execution failure is not established by the available artifacts, and a missing instruction cannot yet be named as its root cause. Execution noncompliance, reference/context anchoring, tool limits, direction mismatch, technical constraints, or another cause remain possible.

Two instruction gaps are supported by inspection:

1. Existing artwork is used as comparison context and style anchors are mapped, but the skill does not expressly say that prototype or rejected artwork is not a positive artistic target unless approved. This leaves room for accidental anchoring.
2. The existing circuit breaker covers quality degradation after a previously approved approach. It does not give an actionable early-stop signal for candidates that remain materially short of the intended result, even when technically valid or cosmetically different. Existing failure logging does not define visual progress.

The current skill is not devoid of safeguards: it controls scope and approvals, requires an actual example and independent feasibility review for substantive recommendations, caps ordinary attempts, and records failures. The change should reuse those controls rather than add another approval stage or retry budget.

## Recommendation

Add concise, general guidance to Art Factory that:

- treats the approved visual objective and explicitly approved references as the target; classifies existing implementation choices as context unless approved or required for preservation;
- preserves rejected decisions as audit evidence without using rejected art as a positive style anchor;
- detects stagnation through actual visual evidence against the agreed criteria, while allowing visible incremental improvement to continue;
- permits small exploration of materially different treatments only for new or unclear direction or recovery;
- recovers by returning to the approved objective and changing the failing reference, method, context, tool, or technical path only when available and authorized;
- counts every candidate and recovery attempt against the current applicable retry limit, without resetting it for prompt, tool, or context changes; and
- escalates unresolved limitations honestly without lowering acceptance criteria.

No change to Star Strider, Art Investigator, approval rights, or the two-reviewer recommendation gate is proposed.

## Independent review record

- **Diagnosis auditor:** `diagnosis_audit` (fresh delegated context). Found the causal attribution unverified; confirmed the two instruction gaps above and advised against claiming the brief proves a process root cause. No objection to a narrowly framed review.
- **Recommendation auditor:** `recommendation_audit` (fresh delegated context). Supported a narrow change, with the safeguards that approved existing assets may remain authoritative, technical adaptation must stay within authorization, alternate contexts/tools are optional when actually available, and routine work must not inherit discovery overhead. Recommended testing a stalled/rejected-art case and a successful incremental-refinement case.
- **Pre-edit evaluator:** `pre_edit_review` (fresh delegated context). Supported the scope and asked that the edit keep actual staged-image comparison, approved exceptions, existing attempt caps, and honest tool/context claims explicit. No blocking objection. Recommended full-skill conflict review, link and whitespace checks, then an independent review of the actual diff.
- **Edited-process reviewer:** `edited_skill_review` (fresh delegated context). Inspected the base and edited skill plus the case record. Found no blocking contradiction or scope issue; confirmed that approval boundaries, retry caps, and honest tool/context claims remain intact. Agreed that the record does not claim improved output.
- **Final publication auditor:** `publication_audit` (fresh delegated context), inspected commit `eecbf43993ca1fbee681711ea5e35936608fd8b3` and PR #2. Found no implementation defect, but advised withholding merge: there is no test suite, CI status, or workflow run, and static checks do not satisfy the conditional test gate.

Audit correction rounds: diagnosis 0; recommendation 0; pre-edit 0. Recovery attempts: 0 (this is a process review/reform, not a recovery execution).

## Candidate changes

On branch `codex/art-factory-stagnation-20261130`, the Art Factory skill now clarifies approved-objective precedence, rejection evidence, optional discovery for new or stuck directions, visual stagnation signals, a materially different recovery path, art-led adaptation within authorization, and attempt-count continuity. One future acceptance case covers both stagnation recovery and successful incremental refinement. README.md indexes this case record. No game project or other skill is changed.

## Validation plan and limits

The repository has no tracked automated test suite or CI workflow. The following baseline-to-candidate instruction-coverage review addresses the requested acceptance cases at the instruction level. “Not run” is intentional: Inquisition prohibits replaying the edited skill during reform. These static checks are not a passing workflow test.

| Case | Baseline instruction coverage | Candidate instruction coverage | Workflow experiment |
| --- | --- | --- | --- |
| Repeated similar or cosmetic variants | Individual attempt cap exists; no explicit visual-stagnation trigger. | Repeated lack of visible movement is a trigger; prompt/reroll changes do not establish progress or reset attempts. | Not run. |
| Rejected artistic decision returns | No explicit handling of rejected work as negative evidence. | Record rejection and reason; rejected work is not a positive reference unless the user approves specific features. | Not run. |
| Prototype artwork anchors a redesign | Compare with original asset and map style anchors, with no explicit priority rule. | Approved direction/references govern; existing assets are positive targets only when approved or preserved by direction. | Not run. |
| Technically valid art remains below target | Technical checks are separate, but validity is not explicitly distinguished from visual progress. | Technical validity alone is not progress; compare actual staged art to agreed visual criteria. | Not run. |
| Successful incremental refinement | No explicit no-recovery boundary. | Visible improvement to a target defect counts as progress and does not trigger unnecessary recovery. | Not run. |
| Generation capability limitation | Tool access must be verified and an unavailable sample is labeled unproven. | Preserve those safeguards; only switch to genuinely available methods and report supported causes or uncertainty. | Not run. |

`git diff --check` and the relative Markdown link scan passed; independent implementation and publication reviews found no blocking implementation issue. GitHub reports PR #2 as mergeable, but its status-check list is empty and it has no workflow runs. No executable test ran. The user asked to merge only if the test passes, so the PR remains open and unmerged; no test failure is claimed.

Inquisition's execution boundary prohibits replaying the updated Art Factory workflow here. Accordingly, no simulated or live baseline/candidate workflow result will be claimed. Later operational evaluation should use real project assets and run evidence to cover: prototype/rejected-art anchoring; a technically valid but visually stagnant sequence; repeated defects across retries; failure caused by unavailable generation capability; and a successful incremental refinement that should not trigger recovery. Record actual image comparisons and applicable retry counts. The reported Star Strider outcome remains unresolved until that evidence is available.

## Publication and rollback

Candidate branch: `codex/art-factory-stagnation-20261130`; the skill change is commit `eecbf43993ca1fbee681711ea5e35936608fd8b3`. PR #2 is open against `main`; the branch and proposed source are published, but the change is not merged. Base commit provides rollback; revert the reform commit if eventually merged. Operational effectiveness is unverified. Next action: run an authorized test that exercises the updated behavior with actual art evidence; merge only if that test passes.
