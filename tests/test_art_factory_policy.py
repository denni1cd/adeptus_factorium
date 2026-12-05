"""Controlled policy tests; these do not claim improvement in a real game."""

from hashlib import sha256
import json
import tempfile
import unittest
from pathlib import Path

from tools.art_factory_policy import (
    CONSERVATION,
    RENAISSANCE,
    PolicyError,
    WorkflowCheckpoint,
    WorkflowProgress,
    conservation_decision,
    development_decision,
    release_decision,
    scene_evaluation,
    select_mode,
    validate_batch_reviews,
    validate_three_approaches,
    verify_evidence,
)


class ArtFactoryPolicyTests(unittest.TestCase):
    def test_conservation_is_default_and_keeps_repair_scope(self):
        self.assertEqual(select_mode(), CONSERVATION)
        self.assertEqual(select_mode("conservation"), CONSERVATION)
        self.assertEqual(
            conservation_decision(
                within_approved_scope=True,
                targets_specific_defect=True,
                preserves_identity=True,
            ),
            (True, []),
        )
        self.assertFalse(conservation_decision(
            within_approved_scope=True,
            targets_specific_defect=False,
            preserves_identity=False,
            unnecessary_redesign=True,
        )[0])

    def test_malformed_boolean_inputs_fail_closed(self):
        with self.assertRaises(PolicyError):
            conservation_decision(
                within_approved_scope="false",
                targets_specific_defect=True,
                preserves_identity=True,
            )
        state = WorkflowCheckpoint("scene:harbor", RENAISSANCE, True)
        with self.assertRaises(PolicyError):
            state.integrate("batch-a", development_accepted="false")
        with self.assertRaises(PolicyError):
            state.record_refinement("painted volumes / flat light / frontal view",
                                    successful="false")
        self.assertEqual(state.integrated_batches, [])
        self.assertEqual(state.unsuccessful_refinements, {})
        with self.assertRaises(PolicyError):
            scene_evaluation(
                mode=RENAISSANCE,
                scene_id="scene:harbor",
                baseline_scene_id="scene:harbor",
                baseline_evidence_verified=True,
                integrated_result_evidence_verified=True,
                combined_result_reviewed=True,
                integrated="false",
                renaissance_authorized=True,
            )

        approaches = [
            {"approach_id": str(index), "creative_basis": f"basis-{index}",
             "materially_distinct": "false" if index == 0 else True,
             "distinction_rationale": "distinct production concept",
             "representative_evidence": [f"asset-{index}.png"]}
            for index in range(3)
        ]
        errors = validate_three_approaches(
            approaches, substantial_problem=True, mode=RENAISSANCE, renaissance_authorized=True
        )
        self.assertTrue(errors)

    def test_renaissance_requires_developer_authorization(self):
        with self.assertRaises(PolicyError):
            select_mode(RENAISSANCE)
        with self.assertRaises(PolicyError):
            select_mode(RENAISSANCE, renaissance_authorized="false")
        with self.assertRaises(PolicyError):
            WorkflowProgress.from_json(
                '{"schema_version":1,"requested_mode":"renaissance",'
                '"renaissance_authorized":"false","objectives":{}}'
            )
        self.assertEqual(select_mode(RENAISSANCE, renaissance_authorized=True), RENAISSANCE)

    def test_substantial_problem_requires_three_material_approaches(self):
        two = [
            {"approach_id": "a", "creative_basis": "painted", "materially_distinct": True,
             "distinction_rationale": "new visual language", "representative_evidence": ["fixture"]},
            {"approach_id": "b", "creative_basis": "painted", "materially_distinct": False,
             "distinction_rationale": "different seed", "representative_evidence": ["fixture"]},
        ]
        self.assertTrue(validate_three_approaches(two, substantial_problem=True,
                                                  mode=RENAISSANCE, renaissance_authorized=True))
        # Conservation does not inherit Renaissance exploration overhead.
        self.assertEqual(validate_three_approaches(two, substantial_problem=True), [])
        three = [
            {"approach_id": "a", "creative_basis": "hand authored painterly", "materially_distinct": True,
             "distinction_rationale": "new material and composition language", "representative_evidence": ["fixture"]},
            {"approach_id": "b", "creative_basis": "modular low poly", "materially_distinct": True,
             "distinction_rationale": "volumetric environment construction", "representative_evidence": ["fixture"]},
            {"approach_id": "c", "creative_basis": "graphic cutout collage", "materially_distinct": True,
             "distinction_rationale": "flat silhouettes and layered lighting", "representative_evidence": ["fixture"]},
        ]
        self.assertEqual(validate_three_approaches(three, substantial_problem=True,
                                                   mode=RENAISSANCE, renaissance_authorized=True), [])
        self.assertEqual(validate_three_approaches([], substantial_problem=False), [])
        with self.assertRaises(PolicyError):
            validate_three_approaches(two, substantial_problem=True, mode=RENAISSANCE)

    def test_third_unsuccessful_refinement_retires_approach(self):
        state = WorkflowCheckpoint("scene:ruins:wall-art", RENAISSANCE, True)
        signature = "painted wall volumes / brush materials / low-angle composition"
        self.assertEqual(state.record_refinement(signature, successful=False,
                                                 candidate_name="wall-candidate-1"), "refine_within_limit")
        self.assertEqual(state.record_refinement(signature, successful=False,
                                                 candidate_name="wall-candidate-2"), "refine_within_limit")
        self.assertEqual(state.record_refinement(signature, successful=False,
                                                 candidate_name="wall-candidate-renamed"),
                         "change_strategy_or_defer")
        # A renamed candidate keeps the same stable strategy signature.
        with self.assertRaises(PolicyError):
            state.record_refinement(signature, successful=False, candidate_name="new-work-unit-name")
        self.assertEqual(state.unsuccessful_refinements[signature], 3)

    def test_renaming_a_nominal_work_unit_reuses_the_same_objective_lineage(self):
        progress = WorkflowProgress(RENAISSANCE, True, "revision-a")
        first_name = progress.checkpoint(
            "scene:ruins:wall-readability", display_name="Candidate A"
        )
        signature = "painted wall volumes / brush materials / low-angle composition"
        first_name.record_refinement(signature, successful=False, candidate_name="Candidate A")
        renamed = progress.checkpoint(
            "scene:ruins:wall-readability", display_name="New nominal production unit"
        )
        renamed.record_refinement(signature, successful=False, candidate_name="Candidate B")
        self.assertEqual(renamed.unsuccessful_refinements[signature], 2)

    def test_imperfect_but_materially_improved_asset_passes_development(self):
        accepted, errors = development_decision({
            "materially_improved": True,
            "direction_compatible": True,
            "technical_integration_passed": True,
            "gameplay_functional": True,
            "performance_acceptable": True,
            "actual_visual_evidence": True,
            "craftsmanship_perfect": False,
        })
        self.assertTrue(accepted, errors)

    def test_attractive_asset_with_technical_defect_is_rejected(self):
        accepted, errors = development_decision({
            "materially_improved": True,
            "direction_compatible": True,
            "technical_integration_passed": False,
            "gameplay_functional": True,
            "performance_acceptable": True,
            "actual_visual_evidence": True,
        })
        self.assertFalse(accepted)
        self.assertIn("technical integration failed or is unverified", errors)

    def test_attractive_asset_with_gameplay_defect_is_rejected(self):
        accepted, errors = development_decision({
            "materially_improved": True,
            "direction_compatible": True,
            "technical_integration_passed": True,
            "gameplay_functional": False,
            "performance_acceptable": True,
            "actual_visual_evidence": True,
        })
        self.assertFalse(accepted)
        self.assertIn("gameplay functionality failed or is unverified", errors)

    def test_experiments_stay_staged_until_development_acceptance(self):
        state = WorkflowCheckpoint("family:crystal-props", RENAISSANCE, True)
        with self.assertRaises(PolicyError):
            state.integrate("batch-candidate-x", development_accepted=False)
        self.assertEqual(state.integrated_batches, [])
        state.integrate("batch-candidate-x", development_accepted=True)
        self.assertEqual(state.integrated_batches, ["batch-candidate-x"])

    def test_deferring_one_asset_does_not_block_unrelated_production(self):
        state = WorkflowCheckpoint("level:harbor", RENAISSANCE, True)
        for _ in range(3):
            state.record_refinement("dock-signage", successful=False)
        state.defer("dock-signage")
        state.integrate("lighting-and-ground-materials", development_accepted=True)
        self.assertEqual(state.deferred_work_units, ["dock-signage"])
        self.assertEqual(state.integrated_batches, ["lighting-and-ground-materials"])

    def test_scene_level_review_requires_baseline_and_integrated_context(self):
        missing = scene_evaluation(
            mode=RENAISSANCE,
            scene_id="scene:harbor",
            baseline_scene_id=None,
            baseline_evidence_verified=False,
            integrated_result_evidence_verified=True,
            combined_result_reviewed=True,
            integrated=True,
            renaissance_authorized=True,
        )
        self.assertFalse(missing[0])
        accepted = scene_evaluation(
            mode=RENAISSANCE,
            scene_id="scene:harbor",
            baseline_scene_id="scene:harbor",
            baseline_evidence_verified=True,
            integrated_result_evidence_verified=True,
            combined_result_reviewed=True,
            integrated=True,
            renaissance_authorized=True,
        )
        self.assertEqual(accepted, (True, []))
        case_insensitive = scene_evaluation(
            mode="RENAISSANCE",
            scene_id="scene:harbor",
            baseline_scene_id="scene:harbor",
            baseline_evidence_verified=True,
            integrated_result_evidence_verified=True,
            combined_result_reviewed=True,
            integrated=True,
            renaissance_authorized=True,
        )
        self.assertEqual(case_insensitive, (True, []))
        with self.assertRaises(PolicyError):
            scene_evaluation(
                mode="rennaissance",
                scene_id="scene:harbor",
                baseline_scene_id=None,
                baseline_evidence_verified=False,
                integrated_result_evidence_verified=False,
                combined_result_reviewed=False,
                integrated=False,
                renaissance_authorized=True,
            )

    def test_development_acceptance_does_not_imply_release_readiness(self):
        dev_accepted, _ = development_decision({
            "materially_improved": True,
            "direction_compatible": True,
            "technical_integration_passed": True,
            "gameplay_functional": True,
            "performance_acceptable": True,
            "actual_visual_evidence": True,
        })
        release_accepted, errors = release_decision(
            development_accepted=dev_accepted,
            craftsmanship_ready=False,
            full_scope_reviewed=False,
            release_validation_passed=False,
        )
        self.assertTrue(dev_accepted)
        self.assertFalse(release_accepted)
        self.assertTrue(errors)

    def test_resume_restores_exhausted_approaches_and_integrated_batches(self):
        state = WorkflowCheckpoint("level:forest", RENAISSANCE, True)
        state.baseline_evidence = [{"path": "art/baseline.png", "sha256": "abc"}]
        state.next_action = "review integrated forest capture"
        for _ in range(3):
            state.record_refinement("painted-foliage", successful=False)
        state.defer("large-tree-canopy")
        state.integrate("ground-cover-batch", development_accepted=True)
        resumed = WorkflowCheckpoint.from_json(state.to_json())
        with self.assertRaises(PolicyError):
            resumed.record_refinement("painted-foliage", successful=False)
        self.assertEqual(resumed.deferred_work_units, ["large-tree-canopy"])
        self.assertEqual(resumed.integrated_batches, ["ground-cover-batch"])
        self.assertEqual(resumed.baseline_evidence, [{"path": "art/baseline.png", "sha256": "abc"}])
        self.assertEqual(resumed.next_action, "review integrated forest capture")

    def test_progress_file_keeps_unrelated_objectives_independent(self):
        progress = WorkflowProgress(RENAISSANCE, True, "revision-a")
        blocked = progress.checkpoint("scene:harbor:signage")
        productive = progress.checkpoint("scene:harbor:lighting")
        for _ in range(3):
            blocked.record_refinement("lettering", successful=False)
        blocked.defer("dock-signage")
        productive.integrate("harbor-lighting", development_accepted=True)

        resumed = WorkflowProgress.from_json(progress.to_json())
        self.assertEqual(resumed.source_revision, "revision-a")
        self.assertIn("lettering", resumed.checkpoint("scene:harbor:signage").retired_approaches)
        self.assertEqual(resumed.checkpoint("scene:harbor:lighting").integrated_batches,
                         ["harbor-lighting"])
        self.assertEqual(resumed.requested_mode, RENAISSANCE)

    def test_published_progress_example_loads_without_losing_mode_or_auth(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    "skills" / "art-factory" / "RENAISSANCE_WORKFLOW.md").read_text(encoding="utf-8")
        example = workflow.split("```json\n", 1)[1].split("\n```", 1)[0]
        resumed = WorkflowProgress.from_json(json.dumps(json.loads(example)))
        self.assertEqual(resumed.requested_mode, RENAISSANCE)
        self.assertTrue(resumed.renaissance_authorized)
        self.assertEqual(resumed.checkpoint("scene:harbor:readability").next_action,
                         "evaluate the integrated harbor capture against baseline")

    def test_default_progress_template_loads_in_conservation_mode(self):
        template = (Path(__file__).resolve().parents[1] /
                    "skills" / "art-factory" / "ART_PROGRESS_TEMPLATE.json").read_text(encoding="utf-8")
        resumed = WorkflowProgress.from_json(template)
        self.assertEqual(resumed.requested_mode, CONSERVATION)
        self.assertFalse(resumed.renaissance_authorized)

    def test_workflow_is_engine_and_game_architecture_agnostic(self):
        state_2d = WorkflowCheckpoint("scene:a", RENAISSANCE, True)
        state_3d = WorkflowCheckpoint("scene:b", RENAISSANCE, True)
        self.assertEqual(state_2d.requested_mode, state_3d.requested_mode)
        self.assertNotIn("engine", state_2d.to_json().lower())
        self.assertNotIn("godot", state_2d.to_json().lower())

    def test_fixture_labels_hash_mismatch_and_reviewer_collisions_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            artifact = root / "build" / "candidate.png"
            artifact.parent.mkdir()
            artifact.write_bytes(b"controlled test fixture; not game art")
            digest = sha256(artifact.read_bytes()).hexdigest()
            fake = {"path": "build/candidate.png", "sha256": digest,
                    "origin": "test_fixture", "source_revision": "test-revision"}
            self.assertFalse(verify_evidence(root, fake)[0])
            tampered = {**fake, "origin": "candidate_artifact", "sha256": "0" * 64}
            self.assertFalse(verify_evidence(root, tampered)[0])

        errors = validate_batch_reviews(
            [
                {"reviewer_id": "reviewer-a", "batch_id": "scene-batch",
                 "evidence_hashes": ["abc"], "direct_inspection": True,
                 "material_findings": "no material issue found"},
                {"reviewer_id": "reviewer-a", "batch_id": "scene-batch",
                 "evidence_hashes": ["abc"], "direct_inspection": False,
                 "material_findings": "looks good"},
            ],
            author_id="artist",
            batch_id="scene-batch",
            evidence_hashes={"abc"},
        )
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
