#!/usr/bin/env python3
"""Validate scene-plan structure and timeline. No external dependencies.
Usage: python3 scripts/validate_plan.py path/to/scene-plan.json
This checks declared data only, not actual render, sync accuracy or artistic quality.
"""
import json
import sys
from pathlib import Path

def validate(plan):
    errors = []
    def need(ok, message):
        if not ok:
            errors.append(message)
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    def integer(value):
        return type(value) is int
    if not isinstance(plan, dict):
        return ["Plan must be an object"]
    fps = plan.get("fps")
    dur = plan.get("duration_frames")
    need(integer(fps) and fps in (24, 30), "fps must be 24 or 30")
    need(plan.get("width") == 1080 and plan.get("height") == 1920, "Expected 1080x1920 portrait default")
    if integer(fps) and fps > 0 and integer(dur):
        need(15 * fps <= dur <= 60 * fps, "Duration must be 15–60 seconds")
    else:
        errors.append("duration_frames and fps must be integers")
    need(nonempty(plan.get("project")), "Project name required")
    audio = plan.get("audio")
    if not isinstance(audio, dict):
        errors.append("audio object required")
        audio = {}
    status = audio.get("status")
    text_source = audio.get("text_source")
    need(status in ("provisional", "user_cues", "verified_reference"), "Invalid timing status")
    need(audio.get("export_audio") is False, "Export must contain no audio streams")
    need(text_source in ("none", "user_supplied", "original_non_lyrical", "mixed_user_supplied_and_original"), "Invalid text source")
    if status == "verified_reference":
        need(nonempty(audio.get("reference_filename")), "Verified reference requires supplied audio filename")
    offset = audio.get("reference_start_seconds")
    need(offset is None or (type(offset) in (int, float) and offset >= 0), "Reference offset must be nonnegative or null")
    identity = plan.get("identity")
    if not isinstance(identity, dict):
        errors.append("identity object required")
    else:
        need(identity.get("foundation") in ("miniature_first", "surreal_first", "balanced"), "Invalid core foundation")
        for field in ("premise", "motif", "light_logic", "continuity"):
            need(nonempty(identity.get(field)), f"identity.{field} is required")
        for field in ("palette", "materials"):
            values = identity.get(field)
            need(isinstance(values, list) and len(values) >= 1 and all(nonempty(x) for x in values),
                 f"identity.{field} must be a nonempty list of strings")
    brief = plan.get("input_brief")
    declared_ids = set()
    covered_ids = set()
    if not isinstance(brief, dict):
        errors.append("input_brief object required")
        brief = {}
    mode = brief.get("mode")
    need(mode in ("theme_only", "user_supplied_lyric_meanings"), "Invalid input_brief mode")
    ids = brief.get("line_ids")
    if isinstance(ids, list) and all(nonempty(x) for x in ids):
        declared_ids = set(ids)
        need(len(ids) == len(declared_ids), "Duplicate line IDs in input_brief")
        if mode == "user_supplied_lyric_meanings":
            need(bool(ids), "Meaning workflow needs at least one stable supplied line ID")
        if mode == "theme_only":
            need(not ids, "Theme-only workflow must not declare lyric meaning IDs")
    else:
        errors.append("input_brief.line_ids must be a list of nonempty IDs")
    scenes = plan.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return errors + ["scenes must be a nonempty list"]
    next_frame = 0
    seen = set()
    for i, shot in enumerate(scenes):
        tag = f"scene {i+1}"
        if not isinstance(shot, dict):
            errors.append(f"{tag}: must be an object")
            continue
        sid = shot.get("id")
        need(nonempty(sid), f"{tag}: id required")
        if nonempty(sid):
            need(sid not in seen, f"{tag}: duplicate id {sid}")
            seen.add(sid)
            tag = sid
        start, end = shot.get("start_frame"), shot.get("end_frame")
        frames_ok = integer(start) and integer(end) and 0 <= start < end
        need(frames_ok, f"{tag}: invalid frame range")
        if frames_ok:
            need(start == next_frame, f"{tag}: gap or overlap, expected start {next_frame}")
            next_frame = end
        for field in ("purpose", "composition", "camera", "lighting", "transition_out"):
            need(nonempty(shot.get(field)), f"{tag}: {field} required")
        layers = shot.get("layers")
        need(isinstance(layers, list) and len(layers) >= 2, f"{tag}: describe at least two distinct layers")
        if isinstance(layers, list):
            names = []
            for layer in layers:
                ok = isinstance(layer, dict) and nonempty(layer.get("name")) and nonempty(layer.get("motion"))
                need(ok, f"{tag}: layer must have name and motion")
                if ok:
                    names.append(layer["name"])
            need(len(set(names)) == len(names), f"{tag}: duplicate layer names")
        line_ids = shot.get("line_ids")
        if isinstance(line_ids, list) and all(nonempty(x) for x in line_ids):
            need(len(line_ids) == len(set(line_ids)), f"{tag}: duplicate supplied meaning IDs")
            need(set(line_ids).issubset(declared_ids), f"{tag}: unknown supplied meaning ID")
            covered_ids.update(line_ids)
        else:
            errors.append(f"{tag}: line_ids must be a list of nonempty IDs")
        cues = shot.get("cue_frames")
        need(isinstance(cues, list), f"{tag}: cue_frames must be a list")
        if isinstance(cues, list):
            if status == "provisional":
                need(not cues, f"{tag}: provisional plan cannot claim song cue frames")
            valid_cues = frames_ok and all(integer(x) and start <= x < end for x in cues)
            need(valid_cues, f"{tag}: cues must be integer frames within shot")
            if valid_cues:
                need(cues == sorted(set(cues)), f"{tag}: cues must be unique and ascending")
        lines = shot.get("text")
        need(isinstance(lines, list), f"{tag}: text must be a list")
        if isinstance(lines, list):
            if text_source == "none":
                need(not lines, f"{tag}: no text allowed without declared text source")
            for line in lines:
                if not isinstance(line, dict):
                    errors.append(f"{tag}: text item must be object")
                    continue
                a, b = line.get("start_frame"), line.get("end_frame")
                need(nonempty(line.get("content")), f"{tag}: text content required")
                valid_range = frames_ok and integer(a) and integer(b) and start <= a < b <= end
                need(valid_range, f"{tag}: invalid text frame range")
                need(nonempty(line.get("placement")), f"{tag}: text placement required")
                s = line.get("source")
                allowed = {"user_supplied", "original_non_lyrical"} if text_source == "mixed_user_supplied_and_original" else {text_source}
                need(s in ("user_supplied", "original_non_lyrical") and s in allowed, f"{tag}: verify text source declaration")
    need(declared_ids.issubset(covered_ids), f"Missing supplied meaning IDs: {sorted(declared_ids - covered_ids)}")
    if integer(dur):
        need(next_frame == dur, f"Final scene ends {next_frame}, expected {dur}")
    return errors

def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        errors = validate(plan)
    except (OSError, ValueError, TypeError) as exc:
        print(f"Invalid plan: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("PLAN FAILED:")
        for e in errors:
            print(f"- {e}")
        return 1
    print("PLAN STRUCTURE PASSED. Inspect actual animation, audio alignment and text provenance separately.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
