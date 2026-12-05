"""Deterministic guardrails shared by Art Factory workflow checks.

The functions in this module check recorded policy inputs. They do not judge
artistic merit, observe gameplay, or authenticate a human's visual judgment.
Production use must pair them with direct inspection of the referenced files.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from hashlib import sha256
import json
from pathlib import Path
from typing import Any, Mapping, Sequence


CONSERVATION = "conservation"
RENAISSANCE = "renaissance"
MAX_UNSUCCESSFUL_REFINEMENTS = 3


class PolicyError(ValueError):
    """Raised when a requested workflow transition violates policy."""


def _require_bool(value: Any, name: str) -> bool:
    if type(value) is not bool:
        raise PolicyError(f"{name} must be a boolean")
    return value


def select_mode(requested: str | None = None, *, renaissance_authorized: bool = False) -> str:
    """Conservation is the default; Renaissance requires explicit authorization."""
    _require_bool(renaissance_authorized, "Renaissance authorization")
    if requested is not None and not isinstance(requested, str):
        raise PolicyError("mode must be a string")
    mode = (requested or CONSERVATION).strip().casefold()
    if mode not in {CONSERVATION, RENAISSANCE}:
        raise PolicyError(f"unknown Art Factory mode: {mode}")
    if mode == RENAISSANCE and not renaissance_authorized:
        raise PolicyError("Renaissance Mode requires developer authorization")
    return mode


def conservation_decision(*, within_approved_scope: bool, targets_specific_defect: bool,
                          preserves_identity: bool, unnecessary_redesign: bool = False) -> tuple[bool, list[str]]:
    """Keep Conservation work focused on approved repairs and refinements."""
    _require_bool(within_approved_scope, "within_approved_scope")
    _require_bool(targets_specific_defect, "targets_specific_defect")
    _require_bool(preserves_identity, "preserves_identity")
    _require_bool(unnecessary_redesign, "unnecessary_redesign")
    errors: list[str] = []
    if not within_approved_scope:
        errors.append("change is outside the approved Conservation scope")
    if not targets_specific_defect:
        errors.append("Conservation work needs a specific defect or refinement objective")
    if not preserves_identity:
        errors.append("the change does not preserve the established visual identity")
    if unnecessary_redesign:
        errors.append("unnecessary redesign is not allowed in Conservation Mode")
    return (not errors, errors)


@dataclass
class WorkflowCheckpoint:
    """Durable, project-independent state for a single stable art objective."""

    objective_id: str
    requested_mode: str = CONSERVATION
    renaissance_authorized: bool = False
    unsuccessful_refinements: dict[str, int] = field(default_factory=dict)
    retired_approaches: list[str] = field(default_factory=list)
    deferred_work_units: list[str] = field(default_factory=list)
    integrated_batches: list[str] = field(default_factory=list)
    baseline_evidence: list[dict[str, str]] = field(default_factory=list)
    approach_notes: dict[str, str] = field(default_factory=dict)
    next_action: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.objective_id, str) or not self.objective_id.strip():
            raise PolicyError("objective_id must be stable and non-empty")
        self.requested_mode = select_mode(
            self.requested_mode,
            renaissance_authorized=self.renaissance_authorized,
        )
        if not isinstance(self.unsuccessful_refinements, dict):
            raise PolicyError("unsuccessful_refinements must be an object")
        if any(not isinstance(key, str) or type(value) is not int or value < 0
               for key, value in self.unsuccessful_refinements.items()):
            raise PolicyError("refinement counts must use string signatures and non-negative integers")
        for name, value in (("retired_approaches", self.retired_approaches),
                            ("deferred_work_units", self.deferred_work_units),
                            ("integrated_batches", self.integrated_batches),
                            ("baseline_evidence", self.baseline_evidence)):
            if not isinstance(value, list):
                raise PolicyError(f"{name} must be an array")
        if any(not isinstance(value, str) for value in self.retired_approaches +
               self.deferred_work_units + self.integrated_batches):
            raise PolicyError("retired/deferred/integrated identifiers must be strings")
        if not isinstance(self.approach_notes, dict) or not isinstance(self.next_action, str):
            raise PolicyError("approach_notes must be an object and next_action a string")
        if any(not isinstance(key, str) or not isinstance(value, str)
               for key, value in self.approach_notes.items()):
            raise PolicyError("approach notes must map string signatures to string notes")
        if any(not isinstance(item, dict) or
               not isinstance(item.get("path"), str) or
               not isinstance(item.get("sha256"), str)
               for item in self.baseline_evidence):
            raise PolicyError("baseline evidence entries must contain path and sha256 strings")
        for signature, count in self.unsuccessful_refinements.items():
            if count >= MAX_UNSUCCESSFUL_REFINEMENTS and signature not in self.retired_approaches:
                self.retired_approaches.append(signature)

    def record_refinement(self, approach_signature: str, *, successful: bool,
                          candidate_name: str | None = None) -> str:
        """Record one refinement under a stable strategy signature; retire after its third failure."""
        # Candidate names are descriptive only and cannot establish a new lineage.
        _ = candidate_name
        _require_bool(successful, "successful")
        if not isinstance(approach_signature, str):
            raise PolicyError("approach_signature must be a string")
        if not approach_signature.strip():
            raise PolicyError("approach_signature must remain stable across candidate renames")
        if approach_signature in self.retired_approaches:
            raise PolicyError("this approach is exhausted; change strategy or defer it")
        count = self.unsuccessful_refinements.get(approach_signature, 0)
        if successful:
            return "progress"
        count += 1
        self.unsuccessful_refinements[approach_signature] = count
        if count >= MAX_UNSUCCESSFUL_REFINEMENTS:
            self.retired_approaches.append(approach_signature)
            return "change_strategy_or_defer"
        return "refine_within_limit"

    def defer(self, work_unit_id: str) -> None:
        if not isinstance(work_unit_id, str):
            raise PolicyError("work_unit_id must be a string")
        if work_unit_id and work_unit_id not in self.deferred_work_units:
            self.deferred_work_units.append(work_unit_id)

    def integrate(self, batch_id: str, *, development_accepted: bool) -> None:
        if not isinstance(batch_id, str):
            raise PolicyError("batch_id must be a string")
        if _require_bool(development_accepted, "development_accepted") is not True:
            raise PolicyError("a candidate cannot replace production artwork before development acceptance")
        if batch_id and batch_id not in self.integrated_batches:
            self.integrated_batches.append(batch_id)

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2, sort_keys=True)

    @classmethod
    def from_json(cls, content: str) -> "WorkflowCheckpoint":
        data = json.loads(content)
        return cls(**data)


@dataclass
class WorkflowProgress:
    """Machine-readable project progress with independent stable objectives."""

    requested_mode: str = CONSERVATION
    renaissance_authorized: bool = False
    source_revision: str = ""
    objectives: dict[str, WorkflowCheckpoint] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.requested_mode = select_mode(
            self.requested_mode,
            renaissance_authorized=self.renaissance_authorized,
        )
        if not isinstance(self.objectives, dict):
            raise PolicyError("objectives must be an object")
        for objective_id, checkpoint in self.objectives.items():
            if objective_id != checkpoint.objective_id:
                raise PolicyError("objective map keys must match stable checkpoint IDs")
            if checkpoint.requested_mode != self.requested_mode:
                raise PolicyError("all objectives in a progress file must use its authorized mode")

    def checkpoint(self, objective_id: str, *, display_name: str | None = None) -> WorkflowCheckpoint:
        """Return one stable objective; display-name changes never create new counters."""
        # Display names are helpful in reports but deliberately excluded from keys.
        _ = display_name
        if not isinstance(objective_id, str):
            raise PolicyError("objective_id must be a stable string")
        if objective_id not in self.objectives:
            self.objectives[objective_id] = WorkflowCheckpoint(
                objective_id,
                self.requested_mode,
                self.renaissance_authorized,
            )
        return self.objectives[objective_id]

    def to_json(self) -> str:
        payload = {
            "schema_version": 1,
            "requested_mode": self.requested_mode,
            "renaissance_authorized": self.renaissance_authorized,
            "source_revision": self.source_revision,
            "objectives": {
                objective_id: {
                    "unsuccessful_refinements": checkpoint.unsuccessful_refinements,
                    "retired_approaches": checkpoint.retired_approaches,
                    "deferred_work_units": checkpoint.deferred_work_units,
                    "integrated_batches": checkpoint.integrated_batches,
                    "baseline_evidence": checkpoint.baseline_evidence,
                    "approach_notes": checkpoint.approach_notes,
                    "next_action": checkpoint.next_action,
                }
                for objective_id, checkpoint in sorted(self.objectives.items())
            },
        }
        return json.dumps(payload, indent=2, sort_keys=True)

    @classmethod
    def from_json(cls, content: str) -> "WorkflowProgress":
        data = json.loads(content)
        if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data.get("schema_version") != 1:
            raise PolicyError("unsupported ART_PROGRESS.json schema version")
        mode = data.get("requested_mode", CONSERVATION)
        authorized = data.get("renaissance_authorized", False)
        if type(authorized) is not bool:
            raise PolicyError("Renaissance authorization in ART_PROGRESS.json must be a boolean")
        if not isinstance(data.get("objectives", {}), dict):
            raise PolicyError("objectives in ART_PROGRESS.json must be an object")
        objectives = {
            objective_id: WorkflowCheckpoint(
                objective_id=objective_id,
                requested_mode=mode,
                renaissance_authorized=authorized,
                **values,
            )
            for objective_id, values in data.get("objectives", {}).items()
            if isinstance(values, dict)
        }
        if len(objectives) != len(data.get("objectives", {})):
            raise PolicyError("each objective checkpoint in ART_PROGRESS.json must be an object")
        return cls(
            requested_mode=mode,
            renaissance_authorized=authorized,
            source_revision=data.get("source_revision", ""),
            objectives=objectives,
        )


def validate_three_approaches(approaches: Sequence[Mapping[str, Any]], *, substantial_problem: bool,
                              mode: str = CONSERVATION,
                              renaissance_authorized: bool = False) -> list[str]:
    """Require three reviewed, materially distinct hypotheses for substantial Renaissance problems.

    The structured fields make the review auditable; only direct inspection can
    determine whether the asserted distinction is real.
    """
    _require_bool(substantial_problem, "substantial_problem")
    selected = select_mode(mode, renaissance_authorized=renaissance_authorized)
    if selected != RENAISSANCE or not substantial_problem:
        return []
    if isinstance(approaches, (str, bytes)) or not isinstance(approaches, Sequence):
        raise PolicyError("approaches must be a sequence of approach records")
    errors: list[str] = []
    if len(approaches) < 3:
        errors.append("substantial problems require at least three distinct approaches")
    if any(not isinstance(item, Mapping) for item in approaches):
        raise PolicyError("each approach must be an object")
    ids = [str(item.get("approach_id", "")).strip() for item in approaches]
    if any(not item for item in ids) or len(set(ids)) != len(ids):
        errors.append("each approach needs a stable, unique approach_id")
    for item in approaches:
        if item.get("materially_distinct") is not True:
            errors.append(f"approach {item.get('approach_id', '?')} lacks a reviewed material distinction")
        rationale = item.get("distinction_rationale")
        if not isinstance(rationale, str) or not rationale.strip():
            errors.append(f"approach {item.get('approach_id', '?')} lacks a distinction rationale")
        evidence = item.get("representative_evidence")
        if (not isinstance(evidence, Sequence) or isinstance(evidence, (str, bytes)) or not evidence or
                any(not isinstance(reference, str) or not reference.strip() for reference in evidence)):
            errors.append(f"approach {item.get('approach_id', '?')} lacks representative evidence")
    # Candidate names and random seeds are deliberately not comparison keys.
    bases = [str(item.get("creative_basis", "")).strip().casefold() for item in approaches]
    if any(not basis for basis in bases) or len(set(bases)) < min(3, len(approaches)):
        errors.append("approaches must use materially different creative bases, not cosmetic variants")
    return list(dict.fromkeys(errors))


def development_decision(candidate: Mapping[str, Any]) -> tuple[bool, list[str]]:
    """Apply development acceptance without a numerical or keyword aesthetic score."""
    if not isinstance(candidate, Mapping):
        raise PolicyError("candidate acceptance inputs must be an object")
    required = {
        "materially_improved": "no meaningful improvement over production artwork",
        "direction_compatible": "incompatible with the approved artistic direction",
        "technical_integration_passed": "technical integration failed or is unverified",
        "gameplay_functional": "gameplay functionality failed or is unverified",
        "performance_acceptable": "performance is unacceptable or unverified",
        "actual_visual_evidence": "actual visual evidence is absent or unverified",
    }
    errors = [message for key, message in required.items() if candidate.get(key) is not True]
    if "material_regression" in candidate and type(candidate["material_regression"]) is not bool:
        raise PolicyError("material_regression must be a boolean")
    if candidate.get("material_regression") is True:
        errors.append("a material regression remains")
    return (not errors, errors)


def release_decision(*, development_accepted: bool, craftsmanship_ready: bool,
                     full_scope_reviewed: bool, release_validation_passed: bool,
                     material_regression: bool = False) -> tuple[bool, list[str]]:
    """Release readiness is a separate, higher bar than development integration."""
    for key, value in (("development_accepted", development_accepted),
                       ("craftsmanship_ready", craftsmanship_ready),
                       ("full_scope_reviewed", full_scope_reviewed),
                       ("release_validation_passed", release_validation_passed),
                       ("material_regression", material_regression)):
        _require_bool(value, key)
    checks = {
        "development_accepted": development_accepted,
        "craftsmanship_ready": craftsmanship_ready,
        "full_scope_reviewed": full_scope_reviewed,
        "release_validation_passed": release_validation_passed,
    }
    errors = [f"release requirement not met: {key}" for key, value in checks.items() if value is not True]
    if material_regression:
        errors.append("release contains a material regression")
    return (not errors, errors)


def verify_evidence(root: str | Path, evidence: Mapping[str, Any]) -> tuple[bool, str]:
    """Check file containment/existence and hash against caller-recorded origin/revision fields."""
    if not isinstance(evidence, Mapping):
        return False, "evidence record must be an object"
    allowed_origins = {"source_asset", "candidate_artifact", "target_game_capture", "technical_log"}
    origin = evidence.get("origin")
    if not isinstance(origin, str):
        return False, "evidence origin must be a recorded string"
    if origin not in allowed_origins:
        return False, "evidence origin is not a production artifact (fixtures and claims cannot pass)"
    if not isinstance(evidence.get("source_revision"), str) or not evidence["source_revision"].strip():
        return False, "evidence has no source revision"
    relative = evidence.get("path")
    if not isinstance(relative, str) or not relative.strip():
        return False, "evidence path is missing"
    project_root = Path(root).resolve()
    artifact = (project_root / relative).resolve()
    if artifact == project_root or not artifact.is_relative_to(project_root):
        return False, "evidence must resolve to a file inside the target project"
    if not artifact.is_file():
        return False, "evidence file does not exist"
    digest = sha256(artifact.read_bytes()).hexdigest()
    if not isinstance(evidence.get("sha256"), str) or digest != evidence["sha256"].lower():
        return False, "evidence hash does not match the referenced file"
    return True, "file and hash match; origin and source revision are recorded"


def validate_batch_reviews(reviews: Sequence[Mapping[str, Any]], *, author_id: str,
                           batch_id: str, evidence_hashes: set[str]) -> list[str]:
    """Check two distinct review records and cited hashes for one coherent batch.

    Identity and direct inspection remain reviewer/workflow responsibilities;
    this shape check does not authenticate them. A missing review returns an
    error; record an unavailable review as a gap rather than claiming a pass.
    """
    if isinstance(reviews, (str, bytes)) or not isinstance(reviews, Sequence):
        return ["reviews must be a sequence of review records"]
    if any(not isinstance(review, Mapping) for review in reviews):
        return ["each review must be an object"]
    if not isinstance(evidence_hashes, set) or any(not isinstance(item, str) for item in evidence_hashes):
        return ["evidence_hashes must be a set of strings"]
    if not isinstance(author_id, str) or not isinstance(batch_id, str):
        return ["author_id and batch_id must be strings"]
    errors: list[str] = []
    if len(reviews) < 2:
        return ["a coherent production batch requires two independent adversarial reviews"]
    if any(not isinstance(item.get("reviewer_id"), str) for item in reviews):
        return ["reviewer_id must be a recorded string"]
    reviewer_ids = [item.get("reviewer_id", "").strip() for item in reviews]
    if any(not reviewer for reviewer in reviewer_ids) or len(set(reviewer_ids)) != len(reviewer_ids):
        errors.append("reviewers need distinct identities and separate records")
    if author_id in reviewer_ids:
        errors.append("the production author cannot count as an independent reviewer")
    for review in reviews:
        if review.get("batch_id") != batch_id:
            errors.append("review must identify the same coherent production batch")
        citations = review.get("evidence_hashes", [])
        if (not isinstance(citations, Sequence) or isinstance(citations, (str, bytes)) or
                any(not isinstance(item, str) for item in citations)):
            errors.append("review evidence_hashes must be an array of strings")
            continue
        cited = set(citations)
        if not cited or not cited.issubset(evidence_hashes):
            errors.append("review must cite hashes from the inspected batch evidence")
        if review.get("direct_inspection") is not True:
            errors.append("review must record direct inspection of source evidence")
        findings = review.get("material_findings")
        if not isinstance(findings, str) or not findings.strip():
            errors.append("review must record material findings or explicitly say none were found")
    return list(dict.fromkeys(errors))


def scene_evaluation(*, mode: str, scene_id: str, baseline_scene_id: str | None,
                     baseline_evidence_verified: bool, integrated_result_evidence_verified: bool,
                     combined_result_reviewed: bool, integrated: bool,
                     renaissance_authorized: bool = False) -> tuple[bool, list[str]]:
    """Renaissance scene acceptance must compare a baseline with the integrated scene."""
    selected = select_mode(mode, renaissance_authorized=renaissance_authorized)
    if selected == CONSERVATION:
        return True, []
    for name, value in (("baseline_evidence_verified", baseline_evidence_verified),
                        ("integrated_result_evidence_verified", integrated_result_evidence_verified),
                        ("combined_result_reviewed", combined_result_reviewed),
                        ("integrated", integrated)):
        _require_bool(value, name)
    if not isinstance(scene_id, str) or (baseline_scene_id is not None and not isinstance(baseline_scene_id, str)):
        raise PolicyError("scene IDs must be strings")
    errors: list[str] = []
    if not baseline_scene_id or baseline_scene_id != scene_id or not baseline_evidence_verified:
        errors.append("scene-level work needs a verified baseline for the same scene")
    if not integrated or not integrated_result_evidence_verified:
        errors.append("scene-level review needs evidence of the integrated result")
    if not combined_result_reviewed:
        errors.append("evaluate the combined scene in gameplay context after integration")
    return (not errors, errors)
