from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R37_readonly_endpoint_bridge_contract"


def main() -> None:
    errors: list[str] = []
    result = json.loads((OUT_DIR / "R37_result.json").read_text(encoding="utf-8"))
    fixture = json.loads((OUT_DIR / "R37_fixture_viewmodel.json").read_text(encoding="utf-8"))
    schema = json.loads((OUT_DIR / "R37_readonly_bridge_schema.json").read_text(encoding="utf-8"))
    if fixture.get("write_allowed") is not False:
        errors.append("fixture_write_allowed_not_false")
    if fixture.get("formal_apply_allowed") is not False:
        errors.append("fixture_formal_apply_not_false")
    for key in [
        "lesson_viewmodel",
        "courseware_preview_viewmodel",
        "classroom_display_preview_viewmodel",
        "materials_index_viewmodel",
        "assessment_rubric_viewmodel",
        "action_gate_state_viewmodel",
    ]:
        if key not in fixture.get("viewmodels", {}):
            errors.append(f"viewmodel_missing:{key}")
    for blocked in ["save_lesson", "export_courseware", "export_worksheet", "write_feishu", "write_memory", "formal_apply"]:
        if blocked not in fixture.get("blocked_objects", []):
            errors.append(f"blocked_object_missing:{blocked}")
    if schema.get("properties", {}).get("write_allowed", {}).get("const") is not False:
        errors.append("schema_write_const_missing")
    for flag in ["runtime_connected", "endpoint_registered", "database_written", "formal_apply_performed"]:
        if result["boundary"].get(flag):
            errors.append(f"boundary_broken:{flag}")
    if result.get("final_status") != "PASS_R37_READONLY_ENDPOINT_BRIDGE_CONTRACT":
        errors.append("final_status_mismatch")
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R37 readonly endpoint bridge contract")


if __name__ == "__main__":
    main()
