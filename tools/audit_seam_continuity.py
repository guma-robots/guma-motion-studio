#!/usr/bin/env python3
"""Zero-dependency open-spec seam continuity and anti-jitter auditor for perf_program/v1 trajectories.

Evaluates 50 Hz multi-robot humanoid motion trajectories against the public
GUMA Motion Studio `perf_program/v1` and `seam_contract/v1` kinematic & safety
envelopes:
  - Per-seam joint angular velocity (|dq/dt|) and acceleration (|d2q/dt2|) spike detection
  - High-frequency jitter index (3rd-derivative jerk RMS, rad/s^3)
  - Pelvis height lower bound (>= 0.55 m)
  - Foot-ground penetration hard reject (foot_z >= -0.005 m)
  - Sustained torso tilt damping envelope (>= 60 deg sustained >= 0.30 s)
  - Multi-robot pairwise XY anti-collision clearance (>= 0.45 m across 1-12x tracks)

Zero external dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

import argparse
import html
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence

SCHEMA_VERSION = "perf_program/v1"
VALID_SCENARIO_FORMATS = frozenset({
    "group_performance",
    "adversarial_sparring",
    "stage_drama",
    "interactive_theater",
    "lrc_vocal_stage",
    "solo_presentation",
    "dual_dialogue",
})

# Published GUMA Motion Studio safety & continuity thresholds (Unitree G1 29-DoF @ 50 Hz)
DEFAULT_MAX_JOINT_VEL_RAD_S = 6.0
DEFAULT_RETIME_JOINT_VEL_RAD_S = 4.5
DEFAULT_MAX_JOINT_ACC_RAD_S2 = 45.0
DEFAULT_MAX_JERK_RMS_RAD_S3 = 600.0
DEFAULT_MIN_PELVIS_Z_M = 0.55
DEFAULT_MIN_FOOT_Z_M = -0.005
DEFAULT_TILT_DAMPING_DEG = 60.0
DEFAULT_TILT_DAMPING_DURATION_S = 0.30
DEFAULT_MIN_ROBOT_SPACING_M = 0.45

MAX_JSON_DEPTH = 64
MAX_JSON_INT_DIGITS = 30


class StrictJSONError(ValueError):
    """Raised on malformed JSON, duplicate keys, NaN/Inf, or depth violations."""


@dataclass(frozen=True)
class AuditFinding:
    code: str
    severity: str  # "error" | "warning"
    robot_id: str
    frame_index: int | None
    message: str


@dataclass(frozen=True)
class SeamAuditResult:
    seam_id: str
    robot_id: str
    frame_index: int
    from_phrase: str
    to_phrase: str
    peak_joint_vel_rad_s: float
    peak_joint_acc_rad_s2: float
    window_jerk_rms_rad_s3: float
    continuity_score: float
    verdict: str  # "ok" | "ok_with_retime" | "reject"
    reason_codes: tuple[str, ...]


@dataclass(frozen=True)
class ProgramAuditReport:
    program_id: str
    schema_version: str
    scenario_format: str
    sample_rate_hz: float
    robot_count: int
    frame_count: int
    passed: bool
    overall_smoothness_score: float
    max_joint_vel_rad_s: float
    max_joint_acc_rad_s2: float
    global_jerk_rms_rad_s3: float
    min_pelvis_z_m: float
    min_foot_z_m: float
    min_inter_robot_spacing_m: float | None
    seams: tuple[SeamAuditResult, ...]
    error_count: int
    warning_count: int
    errors: tuple[AuditFinding, ...]
    warnings: tuple[AuditFinding, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "program_id": self.program_id,
            "schema_version": self.schema_version,
            "scenario_format": self.scenario_format,
            "sample_rate_hz": self.sample_rate_hz,
            "robot_count": self.robot_count,
            "frame_count": self.frame_count,
            "passed": self.passed,
            "overall_smoothness_score": round(self.overall_smoothness_score, 2),
            "max_joint_vel_rad_s": round(self.max_joint_vel_rad_s, 4),
            "max_joint_acc_rad_s2": round(self.max_joint_acc_rad_s2, 4),
            "global_jerk_rms_rad_s3": round(self.global_jerk_rms_rad_s3, 4),
            "min_pelvis_z_m": round(self.min_pelvis_z_m, 4),
            "min_foot_z_m": round(self.min_foot_z_m, 4),
            "min_inter_robot_spacing_m": (
                round(self.min_inter_robot_spacing_m, 4)
                if self.min_inter_robot_spacing_m is not None
                else None
            ),
            "seams": [
                {
                    **asdict(s),
                    "peak_joint_vel_rad_s": round(s.peak_joint_vel_rad_s, 4),
                    "peak_joint_acc_rad_s2": round(s.peak_joint_acc_rad_s2, 4),
                    "window_jerk_rms_rad_s3": round(s.window_jerk_rms_rad_s3, 4),
                    "continuity_score": round(s.continuity_score, 2),
                    "reason_codes": list(s.reason_codes),
                }
                for s in self.seams
            ],
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "errors": [asdict(f) for f in self.errors],
            "warnings": [asdict(f) for f in self.warnings],
        }


def _reject_dup_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in pairs:
        if k in out:
            raise StrictJSONError(f"duplicate JSON key '{k}' is not allowed")
        out[k] = v
    return out


def _reject_constant(val: str) -> Any:
    raise StrictJSONError(f"non-standard JSON constant '{val}' is not allowed")


def _parse_float(raw_num: str) -> float:
    try:
        v = float(raw_num)
    except (ValueError, OverflowError) as exc:
        raise StrictJSONError(f"float '{raw_num}' cannot be parsed") from exc
    if not math.isfinite(v):
        raise StrictJSONError(f"float '{raw_num}' is not finite")
    return v


def _parse_int(raw_num: str) -> int:
    digits = raw_num[1:] if raw_num.startswith("-") else raw_num
    if len(digits) > MAX_JSON_INT_DIGITS:
        raise StrictJSONError(f"integer length {len(digits)} exceeds limit {MAX_JSON_INT_DIGITS}")
    return int(raw_num)


def _check_depth(raw: str) -> None:
    depth = 0
    in_str = False
    esc = False
    for ch in raw:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            depth += 1
            if depth > MAX_JSON_DEPTH:
                raise StrictJSONError(f"JSON nesting depth exceeds {MAX_JSON_DEPTH}")
        elif ch in "}]":
            depth = max(0, depth - 1)


def strict_json_loads(raw: str) -> Any:
    if not isinstance(raw, str):
        raise StrictJSONError("JSON input must be a string")
    _check_depth(raw)
    try:
        return json.loads(
            raw,
            object_pairs_hook=_reject_dup_keys,
            parse_constant=_reject_constant,
            parse_float=_parse_float,
            parse_int=_parse_int,
        )
    except StrictJSONError:
        raise
    except (json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise StrictJSONError(str(exc)) from exc


def _is_num(v: Any) -> bool:
    return not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(float(v))


def _compute_derivatives(
    joint_series: Sequence[Sequence[float]],
    dt: float,
) -> tuple[list[float], list[float], list[float]]:
    """Return per-frame peak |dq/dt|, peak |d2q/dt2|, and per-frame jerk norm RMS across joints."""
    n = len(joint_series)
    if n < 2:
        return [], [], []
    vel_peaks: list[float] = []
    vel_vecs: list[list[float]] = []
    for i in range(n - 1):
        q0, q1 = joint_series[i], joint_series[i + 1]
        v = [(q1[j] - q0[j]) / dt for j in range(len(q0))]
        vel_vecs.append(v)
        vel_peaks.append(max((abs(x) for x in v), default=0.0))

    acc_peaks: list[float] = []
    acc_vecs: list[list[float]] = []
    for i in range(len(vel_vecs) - 1):
        v0, v1 = vel_vecs[i], vel_vecs[i + 1]
        a = [(v1[j] - v0[j]) / dt for j in range(len(v0))]
        acc_vecs.append(a)
        acc_peaks.append(max((abs(x) for x in a), default=0.0))

    jerk_rms_frames: list[float] = []
    for i in range(len(acc_vecs) - 1):
        a0, a1 = acc_vecs[i], acc_vecs[i + 1]
        if not a0:
            jerk_rms_frames.append(0.0)
            continue
        sq = sum(((a1[j] - a0[j]) / dt) ** 2 for j in range(len(a0)))
        jerk_rms_frames.append(math.sqrt(sq / len(a0)))

    return vel_peaks, acc_peaks, jerk_rms_frames


def audit_perf_program(
    data: Any,
    *,
    max_joint_vel_rad_s: float = DEFAULT_MAX_JOINT_VEL_RAD_S,
    retime_joint_vel_rad_s: float = DEFAULT_RETIME_JOINT_VEL_RAD_S,
    max_joint_acc_rad_s2: float = DEFAULT_MAX_JOINT_ACC_RAD_S2,
    max_jerk_rms_rad_s3: float = DEFAULT_MAX_JERK_RMS_RAD_S3,
    min_pelvis_z_m: float = DEFAULT_MIN_PELVIS_Z_M,
    min_foot_z_m: float = DEFAULT_MIN_FOOT_Z_M,
    tilt_damping_deg: float = DEFAULT_TILT_DAMPING_DEG,
    tilt_damping_duration_s: float = DEFAULT_TILT_DAMPING_DURATION_S,
    min_robot_spacing_m: float = DEFAULT_MIN_ROBOT_SPACING_M,
) -> ProgramAuditReport:
    """Deterministically audit a perf_program/v1 motion payload for seam continuity and physics safety."""
    errors: list[AuditFinding] = []
    warnings: list[AuditFinding] = []
    seam_results: list[SeamAuditResult] = []

    def err(code: str, robot_id: str, frame_index: int | None, msg: str) -> None:
        errors.append(AuditFinding(code=code, severity="error", robot_id=robot_id, frame_index=frame_index, message=msg))

    def warn(code: str, robot_id: str, frame_index: int | None, msg: str) -> None:
        warnings.append(AuditFinding(code=code, severity="warning", robot_id=robot_id, frame_index=frame_index, message=msg))

    if not isinstance(data, dict):
        err("ROOT_NOT_OBJECT", "program", None, "Top-level perf_program payload must be a JSON object")
        return ProgramAuditReport(
            program_id="invalid",
            schema_version="unknown",
            scenario_format="unknown",
            sample_rate_hz=0.0,
            robot_count=0,
            frame_count=0,
            passed=False,
            overall_smoothness_score=0.0,
            max_joint_vel_rad_s=0.0,
            max_joint_acc_rad_s2=0.0,
            global_jerk_rms_rad_s3=0.0,
            min_pelvis_z_m=0.0,
            min_foot_z_m=0.0,
            min_inter_robot_spacing_m=None,
            seams=(),
            error_count=len(errors),
            warning_count=0,
            errors=tuple(errors),
            warnings=(),
        )

    sv = data.get("schema_version")
    if sv != SCHEMA_VERSION:
        err("SCHEMA_VERSION_MISMATCH", "program", None, f"Expected schema_version '{SCHEMA_VERSION}', got {sv!r}")

    prog_id = data.get("program_id")
    if not isinstance(prog_id, str) or not prog_id.strip():
        err("INVALID_PROGRAM_ID", "program", None, "program_id must be a non-empty string")
        prog_id = "invalid"

    fmt = data.get("scenario_format")
    if fmt not in VALID_SCENARIO_FORMATS:
        err("INVALID_SCENARIO_FORMAT", "program", None, f"scenario_format must be one of {sorted(VALID_SCENARIO_FORMATS)}")
        fmt = str(fmt)

    hz = data.get("sample_rate_hz")
    if not _is_num(hz) or not (10.0 <= float(hz) <= 200.0):
        err("INVALID_SAMPLE_RATE", "program", None, "sample_rate_hz must be in [10.0, 200.0] Hz")
        sample_hz = 50.0
    else:
        sample_hz = float(hz)
    dt = 1.0 / sample_hz

    robots = data.get("robots")
    if not isinstance(robots, list) or not (1 <= len(robots) <= 12):
        err("INVALID_ROBOT_COUNT", "program", None, "robots must be a list containing 1..12 robot tracks")
        robots = []

    global_max_vel = 0.0
    global_max_acc = 0.0
    all_jerk_sq: list[float] = []
    global_min_pelvis = float("inf")
    global_min_foot = float("inf")
    seen_robot_ids: set[str] = set()
    root_xy_tracks: dict[str, list[tuple[float, float]]] = {}
    frame_counts: set[int] = set()

    sustained_tilt_frames_required = max(1, int(math.ceil(tilt_damping_duration_s * sample_hz)))

    for ridx, rob in enumerate(robots):
        if not isinstance(rob, dict):
            err("INVALID_ROBOT_TRACK", f"robot[{ridx}]", None, "Robot track must be an object")
            continue
        rid = rob.get("robot_id")
        if not isinstance(rid, str) or not rid.strip():
            err("INVALID_ROBOT_ID", f"robot[{ridx}]", None, "robot_id must be a non-empty string")
            rid = f"robot_{ridx}"
        elif rid in seen_robot_ids:
            err("DUPLICATE_ROBOT_ID", rid, None, f"Duplicate robot_id '{rid}'")
        else:
            seen_robot_ids.add(rid)

        frames = rob.get("frames")
        if not isinstance(frames, list) or len(frames) < 4:
            err("INSUFFICIENT_FRAMES", rid, None, "Each robot track requires at least 4 frames for continuity audit")
            continue

        frame_counts.add(len(frames))
        joint_series: list[list[float]] = []
        xy_series: list[tuple[float, float]] = []
        expected_dof: int | None = None
        tilt_streak = 0
        tilt_reported = False

        for fidx, fr in enumerate(frames):
            if not isinstance(fr, dict):
                err("INVALID_FRAME_OBJECT", rid, fidx, "Frame must be an object")
                continue
            rxy = fr.get("root_xy_m")
            if not isinstance(rxy, list) or len(rxy) != 2 or not all(_is_num(x) for x in rxy):
                err("INVALID_ROOT_XY", rid, fidx, "root_xy_m must be [x_m, y_m]")
                xy_series.append((0.0, 0.0))
            else:
                xy_series.append((float(rxy[0]), float(rxy[1])))

            pz = fr.get("pelvis_z_m")
            if not _is_num(pz):
                err("INVALID_PELVIS_Z", rid, fidx, "pelvis_z_m must be a finite number")
            else:
                pzf = float(pz)
                if pzf < global_min_pelvis:
                    global_min_pelvis = pzf
                if pzf < min_pelvis_z_m:
                    err(
                        "PELVIS_HEIGHT_BELOW_MIN",
                        rid,
                        fidx,
                        f"pelvis_z_m {pzf:.3f} m falls below minimum {min_pelvis_z_m:.2f} m",
                    )

            lfz = fr.get("left_foot_z_m")
            rfz = fr.get("right_foot_z_m")
            if not _is_num(lfz) or not _is_num(rfz):
                err("INVALID_FOOT_Z", rid, fidx, "left_foot_z_m and right_foot_z_m must be finite numbers")
            else:
                min_f = min(float(lfz), float(rfz))
                if min_f < global_min_foot:
                    global_min_foot = min_f
                if min_f < min_foot_z_m:
                    err(
                        "FOOT_GROUND_PENETRATION",
                        rid,
                        fidx,
                        f"Foot vertical clearance {min_f:.4f} m penetrates floor threshold {min_foot_z_m:.4f} m",
                    )

            tdeg = fr.get("torso_tilt_deg", 0.0)
            if not _is_num(tdeg) or float(tdeg) < 0.0:
                err("INVALID_TORSO_TILT", rid, fidx, "torso_tilt_deg must be a non-negative finite number")
            else:
                if float(tdeg) >= tilt_damping_deg:
                    tilt_streak += 1
                    if tilt_streak >= sustained_tilt_frames_required and not tilt_reported:
                        err(
                            "TORSO_TILT_DAMPING_TRIGGER",
                            rid,
                            fidx,
                            f"torso_tilt_deg >= {tilt_damping_deg:.1f} deg sustained for {tilt_streak} frames ({tilt_streak * dt:.2f} s >= {tilt_damping_duration_s:.2f} s)",
                        )
                        tilt_reported = True
                else:
                    tilt_streak = 0

            jq = fr.get("joint_rad")
            if not isinstance(jq, list) or len(jq) < 1 or not all(_is_num(x) for x in jq):
                err("INVALID_JOINT_VECTOR", rid, fidx, "joint_rad must be a non-empty list of finite radians")
                continue
            if expected_dof is None:
                expected_dof = len(jq)
            elif len(jq) != expected_dof:
                err("INCONSISTENT_DOF", rid, fidx, f"Expected {expected_dof} joints, got {len(jq)}")
                continue
            joint_series.append([float(x) for x in jq])

        root_xy_tracks[rid] = xy_series
        vel_peaks, acc_peaks, jerk_rms_frames = _compute_derivatives(joint_series, dt)
        if vel_peaks:
            global_max_vel = max(global_max_vel, max(vel_peaks))
        if acc_peaks:
            global_max_acc = max(global_max_acc, max(acc_peaks))
        all_jerk_sq.extend(j * j for j in jerk_rms_frames)

        # Global trajectory spike checks outside seams as well
        for v_idx, vp in enumerate(vel_peaks):
            if vp > max_joint_vel_rad_s:
                err(
                    "JOINT_VEL_SPIKE",
                    rid,
                    v_idx + 1,
                    f"Joint angular velocity {vp:.2f} rad/s exceeds limit {max_joint_vel_rad_s:.2f} rad/s",
                )
        for a_idx, ap in enumerate(acc_peaks):
            if ap > max_joint_acc_rad_s2:
                err(
                    "JOINT_ACC_SPIKE",
                    rid,
                    a_idx + 1,
                    f"Joint angular acceleration {ap:.2f} rad/s^2 exceeds limit {max_joint_acc_rad_s2:.2f} rad/s^2",
                )

        # Evaluate declared seams
        raw_seams = rob.get("seams", [])
        if not isinstance(raw_seams, list):
            err("INVALID_SEAMS_LIST", rid, None, "seams must be a list")
            raw_seams = []
        for sidx, sm in enumerate(raw_seams):
            if not isinstance(sm, dict):
                err("INVALID_SEAM_OBJECT", rid, None, f"seams[{sidx}] must be an object")
                continue
            sid = str(sm.get("seam_id") or f"{rid}_seam_{sidx}")
            f_at = sm.get("frame_index")
            if isinstance(f_at, bool) or not isinstance(f_at, int) or not (1 <= f_at < len(joint_series)):
                err("INVALID_SEAM_FRAME_INDEX", rid, None, f"Seam '{sid}' frame_index {f_at!r} out of range 1..{len(joint_series) - 1}")
                continue
            w_lo_v = max(0, f_at - 2)
            w_hi_v = min(len(vel_peaks), f_at + 2)
            seam_vel = max(vel_peaks[w_lo_v:w_hi_v], default=0.0)

            w_lo_a = max(0, f_at - 2)
            w_hi_a = min(len(acc_peaks), f_at + 2)
            seam_acc = max(acc_peaks[w_lo_a:w_hi_a], default=0.0)

            w_lo_j = max(0, f_at - 3)
            w_hi_j = min(len(jerk_rms_frames), f_at + 2)
            j_slice = jerk_rms_frames[w_lo_j:w_hi_j]
            seam_jerk = math.sqrt(sum(x * x for x in j_slice) / len(j_slice)) if j_slice else 0.0

            reasons: list[str] = []
            verdict = "ok"
            if seam_vel > max_joint_vel_rad_s:
                reasons.append("SEAM_JOINT_VEL_SPIKE")
                verdict = "reject"
            elif seam_vel > retime_joint_vel_rad_s:
                reasons.append("SEAM_RETIME_RECOMMENDED")
                verdict = "ok_with_retime"
                warn(
                    "SEAM_RETIME_RECOMMENDED",
                    rid,
                    f_at,
                    f"Seam '{sid}' peak velocity {seam_vel:.2f} rad/s enters retime band ({retime_joint_vel_rad_s:.2f}..{max_joint_vel_rad_s:.2f} rad/s)",
                )
            if seam_acc > max_joint_acc_rad_s2:
                reasons.append("SEAM_JOINT_ACC_SPIKE")
                verdict = "reject"
            if seam_jerk > max_jerk_rms_rad_s3:
                reasons.append("HIGH_JERK_JITTER")
                verdict = "reject"
                err(
                    "HIGH_JERK_JITTER",
                    rid,
                    f_at,
                    f"Seam '{sid}' jerk RMS {seam_jerk:.1f} rad/s^3 exceeds anti-jitter limit {max_jerk_rms_rad_s3:.1f} rad/s^3",
                )

            vel_pen = min(45.0, max(0.0, (seam_vel / max_joint_vel_rad_s) - 0.5) * 45.0)
            acc_pen = min(35.0, max(0.0, (seam_acc / max_joint_acc_rad_s2) - 0.5) * 35.0)
            jrk_pen = min(20.0, max(0.0, (seam_jerk / max_jerk_rms_rad_s3) - 0.5) * 20.0)
            score = max(0.0, 100.0 - vel_pen - acc_pen - jrk_pen)

            seam_results.append(
                SeamAuditResult(
                    seam_id=sid,
                    robot_id=rid,
                    frame_index=f_at,
                    from_phrase=str(sm.get("from_phrase", "unknown")),
                    to_phrase=str(sm.get("to_phrase", "unknown")),
                    peak_joint_vel_rad_s=seam_vel,
                    peak_joint_acc_rad_s2=seam_acc,
                    window_jerk_rms_rad_s3=seam_jerk,
                    continuity_score=score,
                    verdict=verdict,
                    reason_codes=tuple(reasons),
                )
            )

    if len(frame_counts) > 1:
        err("UNSYNCHRONIZED_TRACK_LENGTHS", "program", None, f"Multi-robot tracks have mismatched frame counts: {sorted(frame_counts)}")

    # Multi-robot pairwise XY spacing gate (>= 0.45 m)
    min_spacing: float | None = None
    rids = list(root_xy_tracks.keys())
    if len(rids) >= 2:
        n_common = min(len(root_xy_tracks[r]) for r in rids)
        collision_logged: set[tuple[str, str]] = set()
        for i in range(len(rids)):
            for j in range(i + 1, len(rids)):
                r1, r2 = rids[i], rids[j]
                t1, t2 = root_xy_tracks[r1], root_xy_tracks[r2]
                for fidx in range(n_common):
                    dist = math.hypot(t1[fidx][0] - t2[fidx][0], t1[fidx][1] - t2[fidx][1])
                    if min_spacing is None or dist < min_spacing:
                        min_spacing = dist
                    if dist < min_robot_spacing_m and (r1, r2) not in collision_logged:
                        err(
                            "INTER_ROBOT_COLLISION_RISK",
                            f"{r1}<->{r2}",
                            fidx,
                            f"Pairwise separation {dist:.3f} m falls below minimum {min_robot_spacing_m:.2f} m",
                        )
                        collision_logged.add((r1, r2))

    global_jerk_rms = math.sqrt(sum(all_jerk_sq) / len(all_jerk_sq)) if all_jerk_sq else 0.0
    if global_jerk_rms > max_jerk_rms_rad_s3:
        err(
            "GLOBAL_HIGH_JERK_JITTER",
            "program",
            None,
            f"Global trajectory jerk RMS {global_jerk_rms:.1f} rad/s^3 exceeds anti-jitter threshold {max_jerk_rms_rad_s3:.1f} rad/s^3",
        )

    if seam_results:
        base_score = sum(s.continuity_score for s in seam_results) / len(seam_results)
    else:
        vel_pen = min(50.0, max(0.0, (global_max_vel / max_joint_vel_rad_s) - 0.5) * 50.0)
        jrk_pen = min(50.0, max(0.0, (global_jerk_rms / max_jerk_rms_rad_s3) - 0.5) * 50.0)
        base_score = max(0.0, 100.0 - vel_pen - jrk_pen)

    if errors:
        base_score = min(base_score, max(0.0, 65.0 - 10.0 * min(6, len(errors))))

    return ProgramAuditReport(
        program_id=prog_id,
        schema_version=str(sv) if isinstance(sv, str) else "invalid",
        scenario_format=fmt,
        sample_rate_hz=sample_hz,
        robot_count=len(robots),
        frame_count=max(frame_counts) if frame_counts else 0,
        passed=len(errors) == 0,
        overall_smoothness_score=base_score,
        max_joint_vel_rad_s=global_max_vel,
        max_joint_acc_rad_s2=global_max_acc,
        global_jerk_rms_rad_s3=global_jerk_rms,
        min_pelvis_z_m=0.0 if not math.isfinite(global_min_pelvis) else global_min_pelvis,
        min_foot_z_m=0.0 if not math.isfinite(global_min_foot) else global_min_foot,
        min_inter_robot_spacing_m=min_spacing,
        seams=tuple(seam_results),
        error_count=len(errors),
        warning_count=len(warnings),
        errors=tuple(errors),
        warnings=tuple(warnings),
    )


def format_markdown_report(report: ProgramAuditReport) -> str:
    status = "PASS" if report.passed else "FAIL"
    spacing_txt = f"{report.min_inter_robot_spacing_m:.3f} m" if report.min_inter_robot_spacing_m is not None else "n/a (single robot)"
    lines = [
        f"# GUMA Motion Studio Seam Continuity & Anti-Jitter Audit - `{report.program_id}`",
        "",
        f"- **Status**: **{status}** | **Overall Smoothness Score**: `{report.overall_smoothness_score:.2f} / 100`",
        f"- **Format**: `{report.scenario_format}` | **Sample Rate**: `{report.sample_rate_hz:.1f} Hz` | **Robots**: `{report.robot_count}` | **Frames**: `{report.frame_count}`",
        f"- **Peak Joint Velocity**: `{report.max_joint_vel_rad_s:.3f} rad/s` | **Peak Joint Accel**: `{report.max_joint_acc_rad_s2:.3f} rad/s^2` | **Global Jerk RMS**: `{report.global_jerk_rms_rad_s3:.2f} rad/s^3`",
        f"- **Min Pelvis Height**: `{report.min_pelvis_z_m:.3f} m` | **Min Foot Clearance**: `{report.min_foot_z_m:.4f} m` | **Min Inter-Robot Spacing**: `{spacing_txt}`",
        "",
        "## Seam Contract Verdicts (`seam_contract/v1`)",
        "",
        "| Seam ID | Robot | Frame | Transition | Peak Vel (rad/s) | Peak Acc (rad/s^2) | Jerk RMS | Score | Verdict |",
        "| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for s in report.seams:
        lines.append(
            f"| `{s.seam_id}` | `{s.robot_id}` | {s.frame_index} | `{s.from_phrase}` -> `{s.to_phrase}` | "
            f"{s.peak_joint_vel_rad_s:.2f} | {s.peak_joint_acc_rad_s2:.2f} | {s.window_jerk_rms_rad_s3:.1f} | "
            f"{s.continuity_score:.1f} | **{s.verdict}** |"
        )
    if not report.seams:
        lines.append("| _none_ | - | - | - | - | - | - | - | - |")
    if report.errors:
        lines.extend(["", "## Safety & Continuity Violations", ""])
        for e in report.errors:
            lines.append(f"- **`{e.code}`** (`{e.robot_id}`, frame `{e.frame_index}`): {e.message}")
    return "\n".join(lines) + "\n"


def render_audit_html(report: ProgramAuditReport) -> str:
    payload = json.dumps(report.to_dict(), ensure_ascii=True).replace("</", "<\\/")
    title = html.escape(f"Seam Continuity Audit — {report.program_id}")
    color = "#10b981" if report.passed else "#ef4444"
    badge = "PASS" if report.passed else "FAIL"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><title>{title}</title>
<style>
  body {{ margin:0; padding:24px; font-family:ui-sans-serif,system-ui,sans-serif; background:#0b1120; color:#e5e7eb; }}
  .wrap {{ max-width:980px; margin:0 auto; }}
  .badge {{ display:inline-block; padding:3px 10px; border-radius:4px; background:{color}; color:#fff; font-weight:700; font-size:13px; }}
  .grid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:16px 0; }}
  .card {{ background:#111827; border:1px solid #1f2937; border-radius:8px; padding:12px; }}
  .k {{ font-size:12px; color:#9ca3af; }} .v {{ font-size:20px; font-weight:700; margin-top:4px; }}
  table {{ width:100%; border-collapse:collapse; margin-top:16px; background:#111827; border-radius:8px; overflow:hidden; }}
  th, td {{ padding:10px 12px; border-bottom:1px solid #1f2937; text-align:left; font-size:13px; }}
  th {{ background:#0f172a; color:#94a3b8; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>{title} <span class="badge">{badge}</span></h1>
  <div class="grid">
    <div class="card"><div class="k">Smoothness Score</div><div class="v">{report.overall_smoothness_score:.1f} / 100</div></div>
    <div class="card"><div class="k">Peak Joint Vel</div><div class="v">{report.max_joint_vel_rad_s:.2f} rad/s</div></div>
    <div class="card"><div class="k">Global Jerk RMS</div><div class="v">{report.global_jerk_rms_rad_s3:.1f} rad/s³</div></div>
    <div class="card"><div class="k">Min Pelvis Height</div><div class="v">{report.min_pelvis_z_m:.3f} m</div></div>
  </div>
  <pre id="raw" style="background:#0f172a;border:1px solid #1f2937;padding:14px;border-radius:8px;overflow:auto;font-size:12px;"></pre>
</div>
<script>
const REPORT = {payload};
document.getElementById("raw").textContent = JSON.stringify(REPORT, null, 2);
</script>
</body>
</html>
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="audit_seam_continuity.py",
        description="Audit perf_program/v1 50 Hz robot motion trajectories for seam continuity, jitter, and physics safety.",
    )
    parser.add_argument("program_json", help="Path to a perf_program/v1 trajectory JSON file.")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format (default: json).")
    parser.add_argument("--export-html", default=None, help="Optional output path for standalone HTML audit report.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2

    path = Path(args.program_json)
    try:
        raw = path.read_text(encoding="utf-8")
        parsed = strict_json_loads(raw)
    except (OSError, UnicodeDecodeError, StrictJSONError) as exc:
        print(json.dumps({"error": "input_error", "detail": str(exc)}, indent=2))
        return 2

    report = audit_perf_program(parsed)
    if args.export_html:
        Path(args.export_html).write_text(render_audit_html(report), encoding="utf-8")

    if args.format == "markdown":
        sys.stdout.write(format_markdown_report(report))
    else:
        print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False, allow_nan=False))
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
