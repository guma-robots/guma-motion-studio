"""Comprehensive unit/pytest suite for tools/audit_seam_continuity.py (18 tests)."""

from __future__ import annotations

import copy
import io
import json
import math
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import audit_seam_continuity as asc  # noqa: E402

SAMPLE_PROGRAM = REPO_ROOT / "examples" / "sample_perf_program.json"


def _load_sample() -> dict:
    return json.loads(SAMPLE_PROGRAM.read_text(encoding="utf-8"))


class TestAuditSeamContinuity(unittest.TestCase):
    def test_01_sample_perf_program_passes_all_continuity_and_safety_gates(self) -> None:
        data = _load_sample()
        rep = asc.audit_perf_program(data)
        self.assertTrue(rep.passed, f"Unexpected errors: {rep.errors}")
        self.assertEqual(rep.error_count, 0)
        self.assertEqual(rep.robot_count, 2)
        self.assertGreaterEqual(rep.overall_smoothness_score, 90.0)
        self.assertGreaterEqual(rep.min_pelvis_z_m, 0.55)
        self.assertGreaterEqual(rep.min_foot_z_m, -0.005)
        self.assertIsNotNone(rep.min_inter_robot_spacing_m)
        self.assertGreaterEqual(rep.min_inter_robot_spacing_m or 0.0, 0.45)
        self.assertEqual(len(rep.seams), 4)
        self.assertTrue(all(s.verdict == "ok" for s in rep.seams))

    def test_02_detects_joint_velocity_spike_at_seam_and_rejects(self) -> None:
        d = _load_sample()
        # Inject abrupt 0.25 rad single-frame step jump at frame 20 (0.25 / 0.02 = 12.5 rad/s > 6.0)
        for i in range(20, len(d["robots"][0]["frames"])):
            d["robots"][0]["frames"][i]["joint_rad"][0] += 0.25
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("JOINT_VEL_SPIKE", {e.code for e in rep.errors})
        seam0 = [s for s in rep.seams if s.robot_id == "g1_lead" and s.frame_index == 20][0]
        self.assertEqual(seam0.verdict, "reject")
        self.assertIn("SEAM_JOINT_VEL_SPIKE", seam0.reason_codes)

    def test_03_detects_soft_retime_velocity_band_warning(self) -> None:
        d = _load_sample()
        # Smooth ramp peaking at ~5.0 rad/s (inside 4.5..6.0 soft band) with low acceleration
        frames = d["robots"][0]["frames"]
        q = 0.0
        for idx, fr in enumerate(frames):
            # Bell-shaped velocity curve peaking at 5.0 rad/s at frame 20 (sigma=8 frames => peak acc ~ 19 rad/s^2)
            vel = 5.0 * math.exp(-((idx - 20) ** 2) / (2.0 * 8.0 * 8.0))
            q += vel * 0.02
            fr["joint_rad"] = [round(q, 6)] + [0.0] * (len(fr["joint_rad"]) - 1)
        rep = asc.audit_perf_program(d)
        self.assertTrue(rep.passed, f"Unexpected errors: {rep.errors}")
        seam0 = [s for s in rep.seams if s.robot_id == "g1_lead" and s.frame_index == 20][0]
        self.assertEqual(seam0.verdict, "ok_with_retime")
        self.assertIn("SEAM_RETIME_RECOMMENDED", {w.code for w in rep.warnings})

    def test_04_detects_high_frequency_jitter_jerk_rms(self) -> None:
        d = _load_sample()
        # Inject alternating +/- 0.015 rad 25 Hz buzz (low vel 1.5 rad/s, high jerk > 1000 rad/s^3)
        for idx, fr in enumerate(d["robots"][0]["frames"]):
            buzz = 0.015 if idx % 2 == 0 else -0.015
            fr["joint_rad"] = [x + buzz for x in fr["joint_rad"]]
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        codes = {e.code for e in rep.errors}
        self.assertTrue("HIGH_JERK_JITTER" in codes or "GLOBAL_HIGH_JERK_JITTER" in codes)

    def test_05_rejects_pelvis_height_below_0_55m(self) -> None:
        d = _load_sample()
        d["robots"][0]["frames"][12]["pelvis_z_m"] = 0.49
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("PELVIS_HEIGHT_BELOW_MIN", {e.code for e in rep.errors})

    def test_06_rejects_foot_ground_penetration(self) -> None:
        d = _load_sample()
        d["robots"][1]["frames"][15]["left_foot_z_m"] = -0.018
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("FOOT_GROUND_PENETRATION", {e.code for e in rep.errors})

    def test_07_triggers_torso_tilt_damping_after_0_30s_sustained(self) -> None:
        d = _load_sample()
        # 15 consecutive frames at 50 Hz = 0.30 s >= threshold
        for idx in range(10, 25):
            d["robots"][0]["frames"][idx]["torso_tilt_deg"] = 62.0
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("TORSO_TILT_DAMPING_TRIGGER", {e.code for e in rep.errors})

    def test_08_allows_brief_torso_tilt_under_0_30s(self) -> None:
        d = _load_sample()
        # 10 consecutive frames = 0.20 s < 0.30 s
        for idx in range(10, 20):
            d["robots"][0]["frames"][idx]["torso_tilt_deg"] = 61.0
        rep = asc.audit_perf_program(d)
        self.assertTrue(rep.passed, f"Unexpected errors: {rep.errors}")

    def test_09_rejects_inter_robot_spacing_below_0_45m(self) -> None:
        d = _load_sample()
        d["robots"][1]["frames"][18]["root_xy_m"] = [
            d["robots"][0]["frames"][18]["root_xy_m"][0] + 0.30,
            d["robots"][0]["frames"][18]["root_xy_m"][1],
        ]
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("INTER_ROBOT_COLLISION_RISK", {e.code for e in rep.errors})
        self.assertLess(rep.min_inter_robot_spacing_m or 99.0, 0.45)

    def test_10_rejects_wrong_schema_version_and_invalid_scenario_format(self) -> None:
        d = _load_sample()
        d["schema_version"] = "perf_program/v99"
        d["scenario_format"] = "unknown_mode"
        rep = asc.audit_perf_program(d)
        codes = {e.code for e in rep.errors}
        self.assertIn("SCHEMA_VERSION_MISMATCH", codes)
        self.assertIn("INVALID_SCENARIO_FORMAT", codes)

    def test_11_rejects_duplicate_robot_ids_and_unsynchronized_frame_counts(self) -> None:
        d = _load_sample()
        d["robots"][1]["robot_id"] = d["robots"][0]["robot_id"]
        d["robots"][1]["frames"].pop()
        rep = asc.audit_perf_program(d)
        codes = {e.code for e in rep.errors}
        self.assertIn("DUPLICATE_ROBOT_ID", codes)
        self.assertIn("UNSYNCHRONIZED_TRACK_LENGTHS", codes)

    def test_12_rejects_robot_count_above_12(self) -> None:
        d = _load_sample()
        d["robots"] = [copy.deepcopy(d["robots"][0]) for _ in range(13)]
        for i, r in enumerate(d["robots"]):
            r["robot_id"] = f"g1_{i}"
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("INVALID_ROBOT_COUNT", {e.code for e in rep.errors})

    def test_13_rejects_inconsistent_joint_dof_mid_track(self) -> None:
        d = _load_sample()
        d["robots"][0]["frames"][5]["joint_rad"].append(0.0)
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("INCONSISTENT_DOF", {e.code for e in rep.errors})

    def test_14_rejects_out_of_range_seam_frame_index(self) -> None:
        d = _load_sample()
        d["robots"][0]["seams"][0]["frame_index"] = 9999
        rep = asc.audit_perf_program(d)
        self.assertFalse(rep.passed)
        self.assertIn("INVALID_SEAM_FRAME_INDEX", {e.code for e in rep.errors})

    def test_15_strict_json_rejects_duplicate_keys_nan_and_deep_nesting(self) -> None:
        for bad in (
            '{"program_id": "a", "program_id": "b"}',
            '{"sample_rate_hz": NaN}',
            '{"sample_rate_hz": Infinity}',
            ("[" * 80) + ("]" * 80),
        ):
            with self.assertRaises(asc.StrictJSONError):
                asc.strict_json_loads(bad)

    def test_16_cli_json_and_markdown_outputs_and_html_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            html_out = Path(tmp) / "audit.html"
            buf_json = io.StringIO()
            with redirect_stdout(buf_json):
                rc1 = asc.main([str(SAMPLE_PROGRAM), "--export-html", str(html_out)])
            self.assertEqual(rc1, 0)
            parsed = json.loads(buf_json.getvalue())
            self.assertTrue(parsed["passed"])
            self.assertEqual(len(parsed["seams"]), 4)
            html_txt = html_out.read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", html_txt)
            self.assertIn("g1-taichi-duet-50hz-demo", html_txt)

            buf_md = io.StringIO()
            with redirect_stdout(buf_md):
                rc2 = asc.main([str(SAMPLE_PROGRAM), "--format", "markdown"])
            self.assertEqual(rc2, 0)
            self.assertIn("Seam Contract Verdicts", buf_md.getvalue())

    def test_17_cli_exit_1_on_faulty_seam_and_exit_2_on_malformed_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fault_path = Path(tmp) / "fault.json"
            d = _load_sample()
            d["robots"][0]["frames"][20]["pelvis_z_m"] = 0.40
            fault_path.write_text(json.dumps(d), encoding="utf-8")
            buf1 = io.StringIO()
            with redirect_stdout(buf1):
                rc1 = asc.main([str(fault_path)])
            self.assertEqual(rc1, 1)

            broken = Path(tmp) / "broken.json"
            broken.write_text('{"a": 1, "a": 2}', encoding="utf-8")
            buf2 = io.StringIO()
            with redirect_stdout(buf2):
                rc2 = asc.main([str(broken)])
            self.assertEqual(rc2, 2)

    def test_18_single_robot_track_runs_with_null_inter_robot_spacing(self) -> None:
        d = _load_sample()
        d["robots"] = [d["robots"][0]]
        rep = asc.audit_perf_program(d)
        self.assertTrue(rep.passed)
        self.assertIsNone(rep.min_inter_robot_spacing_m)


if __name__ == "__main__":
    unittest.main()
