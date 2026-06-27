from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R35_compact_teacher_experience_review_package"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    from backend.xiaobei_ai import (
        prep_room_continuous_experience_candidate_preview_1013R_R35_R39 as r35_r39,
    )

    errors: list[str] = []
    r35 = r35_r39.build_r35_package()
    product_html = OUT_DIR / "prep_room_R35_product_mode.html"
    review_html = OUT_DIR / "prep_room_R35_review_mode.html"
    scenarios_path = OUT_DIR / "1013R_R35_teacher_experience_scenarios.json"
    for path in [
        product_html,
        review_html,
        scenarios_path,
        OUT_DIR / "1013R_R35_product_dom_smoke.json",
        OUT_DIR / "1013R_R35_review_dom_smoke.json",
        OUT_DIR / "1013R_R35_screenshot_smoke.json",
        OUT_DIR / "teacher_walkthrough_R35.md",
        OUT_DIR / "GPT_REVIEW_NOTE.md",
    ]:
        if not path.exists():
            errors.append(f"missing:{path.name}")
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))

    product = product_html.read_text(encoding="utf-8", errors="ignore")
    review = review_html.read_text(encoding="utf-8", errors="ignore")
    scenarios = read_json(scenarios_path)
    product_smoke = read_json(OUT_DIR / "1013R_R35_product_dom_smoke.json")
    review_smoke = read_json(OUT_DIR / "1013R_R35_review_dom_smoke.json")
    screenshot = read_json(OUT_DIR / "1013R_R35_screenshot_smoke.json")

    if len(scenarios) != 5:
        errors.append("scenario_count_not_5")
    messy = next((item for item in scenarios if item.get("user_input") == "这段教案太乱"), None)
    if not messy:
        errors.append("messy_lesson_scenario_missing")
    else:
        if messy.get("problem_target") != "4级内容组织问题":
            errors.append("messy_lesson_problem_target_not_level_4")
        if messy.get("diagnosis_entry") != "顶部小教状态/判断区":
            errors.append("messy_lesson_diagnosis_entry_wrong")
        if messy.get("frame_level", {}).get("primary_frame_level") != 4:
            errors.append("messy_lesson_primary_frame_not_4")
    forbidden_visible_phrase = "审核" + "生成物"
    if forbidden_visible_phrase in product or forbidden_visible_phrase in review:
        errors.append("forbidden_visible_phrase_present")
    if '[data-shiwei-hide-after-review="true"]' not in product or "display: none" not in product:
        errors.append("product_mode_does_not_hide_review_layers")
    if 'data-shiwei-hide-after-review="true"' not in review:
        errors.append("review_mode_missing_hide_after_review_markers")
    if not product_smoke.get("pass"):
        errors.append("product_dom_smoke_failed")
    if not review_smoke.get("pass"):
        errors.append("review_dom_smoke_failed")
    if screenshot.get("available") and screenshot.get("truthful_status") == "fallback":
        errors.append("screenshot_status_inconsistent")
    for flag in ["runtime_connected", "provider_called", "model_called", "database_written", "formal_apply_performed"]:
        if r35["boundary"].get(flag):
            errors.append(f"boundary_broken:{flag}")

    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R35 compact teacher experience review package")


if __name__ == "__main__":
    main()
