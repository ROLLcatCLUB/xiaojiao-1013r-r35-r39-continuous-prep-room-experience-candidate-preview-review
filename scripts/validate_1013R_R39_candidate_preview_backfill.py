from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R39_candidate_preview_backfill"


def main() -> None:
    errors: list[str] = []
    result = json.loads((OUT_DIR / "R39_result.json").read_text(encoding="utf-8"))
    state = json.loads((OUT_DIR / "R39_candidate_preview_state.json").read_text(encoding="utf-8"))
    html = (OUT_DIR / "R39_product_mode_candidate_preview.html").read_text(encoding="utf-8", errors="ignore")
    for token in [
        "修改前",
        "修改后",
        "小教建议",
        "风险提醒",
        "教师确认门",
        "source=mock_candidate_fixture",
        "provider_call=false",
        "formal_apply_allowed=false",
        "保存=blocked",
        "导出=blocked",
    ]:
        if token not in html:
            errors.append(f"html_token_missing:{token}")
    forbidden_visible_phrase = "审核" + "生成物"
    if forbidden_visible_phrase in html:
        errors.append("forbidden_visible_phrase_present")
    if state.get("does_not_overwrite_original_lesson") is not True:
        errors.append("overwrite_guard_missing")
    if state.get("write_allowed") is not False:
        errors.append("write_allowed_not_false")
    if state.get("formal_apply_allowed") is not False:
        errors.append("formal_apply_not_false")
    for flag in ["provider_called", "model_called", "database_written", "save_performed", "export_performed", "formal_apply_performed"]:
        if result["boundary"].get(flag):
            errors.append(f"boundary_broken:{flag}")
    if result.get("final_status") != "PASS_R39_CANDIDATE_PREVIEW_BACKFILL":
        errors.append("final_status_mismatch")
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R39 candidate preview backfill")


if __name__ == "__main__":
    main()
