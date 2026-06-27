from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R36_runtime_gate_audit_only"


def main() -> None:
    errors: list[str] = []
    result_path = OUT_DIR / "1013R_R36_result.json"
    matrix_path = OUT_DIR / "1013R_R36_runtime_gate_audit_matrix.json"
    if not result_path.exists() or not matrix_path.exists():
        raise SystemExit("FAIL: missing R36 result or matrix")
    result = json.loads(result_path.read_text(encoding="utf-8"))
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    decisions = {row["decision"] for row in matrix}
    for needed in ["allow_readonly", "allow_fixture_only", "hold", "forbidden"]:
        if needed not in decisions:
            errors.append(f"decision_missing:{needed}")
    forbidden = {row["capability"] for row in matrix if row["decision"] == "forbidden"}
    for capability in ["写数据库", "写飞书", "写记忆", "formal apply", "学生数据读取"]:
        if capability not in forbidden:
            errors.append(f"forbidden_capability_missing:{capability}")
    hold = {row["capability"] for row in matrix if row["decision"] == "hold"}
    for capability in ["保存备课本", "导出课件", "导出学习单"]:
        if capability not in hold:
            errors.append(f"hold_capability_missing:{capability}")
    for flag in ["runtime_connected", "provider_called", "model_called", "database_written", "formal_apply_performed"]:
        if result["boundary"].get(flag):
            errors.append(f"boundary_broken:{flag}")
    if result.get("final_status") != "PASS_R36_RUNTIME_GATE_AUDIT_ONLY":
        errors.append("final_status_mismatch")
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R36 runtime gate audit only")


if __name__ == "__main__":
    main()
